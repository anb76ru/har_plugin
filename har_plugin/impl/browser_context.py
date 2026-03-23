from typing import  *
from pathlib import Path
from har_plugin.impl.str_utils import escape_regex_flags
RouteFromHarNotFoundPolicy = Literal["abort", "fallback"]
HarMode = Literal["full", "minimal"]
from har_plugin.impl.connection import ChannelOwner, from_channel
from har_plugin.impl.har_router import HarRouter
from har_plugin.impl.helper import HarRecordingMetadata, URLMatch, RouteHandlerCallback, RouteHandler
from har_plugin.impl.fetch import APIRequestContext
from har_plugin.impl.artifact import Artifact
import asyncio

class BrowserContext(ChannelOwner):
    """Класс асинхронного получения har-файла"""

    def __init__(self, parent: ChannelOwner, type: str, guid: str, initializer: Dict):
        super().__init__(parent, type, guid, initializer)
        self._har_recorders: Dict[str, HarRecordingMetadata] = {}
        self._har_routers: List[HarRouter] = []
        self._routes: List[RouteHandler] = []
        self._options: Dict[str, Any] = initializer["options"]
        self._base_url: Optional[str] = self._options.get("baseURL")
        self._closing_or_closed = False
        self._request: APIRequestContext = from_channel(initializer["requestContext"])
        self._closed_future: asyncio.Future = asyncio.Future()


    async def _record_into_har(
        self,
        har: Union[Path, str],
        # page: Optional[Page] = None, # как будто нам это не надо
        page = None,
        url: Union[Pattern[str], str] = None,
        # update_content: HarContentPolicy = None, как будто бы не надо
        update_content = None,
        update_mode: HarMode = None,
    ) -> None:
        update_content = update_content or "attach"
        params: Dict[str, Any] = {
            "options": {
                "zip": str(har).endswith(".zip"),
                "content": update_content,
                "urlGlob": url if isinstance(url, str) else None,
                "urlRegexSource": url.pattern if isinstance(url, Pattern) else None,
                "urlRegexFlags": (
                    escape_regex_flags(url) if isinstance(url, Pattern) else None
                ),
                "mode": update_mode or "minimal",
            }
        }
        if page:
            params["page"] = page._channel
        har_id = await self._channel.send("harStart", None, params)
        self._har_recorders[har_id] = {
            "path": str(har),
            "content": update_content,
        }

    async def route_from_har(
        self,
        har: Union[Path, str],
        url: Union[Pattern[str], str] = None,
        notFound: RouteFromHarNotFoundPolicy = None,
        update: bool = None,
        updateContent: Literal["attach", "embed"] = None,
        updateMode: HarMode = None,
    ) -> None:
        if update:
            await self._record_into_har(
                har=har,
                page=None,
                url=url,
                update_content=updateContent,
                update_mode=updateMode,
            )
            return
        router = await HarRouter.create(
            local_utils=self._connection.local_utils,
            file=str(har),
            not_found_action=notFound or "abort",
            url_matcher=url,
        )
        self._har_routers.append(router)
        await router.add_context_route(self)

    async def _update_interception_patterns(self) -> None:
        patterns = RouteHandler.prepare_interception_patterns(self._routes)
        await self._channel.send(
            "setNetworkInterceptionPatterns", None, {"patterns": patterns}
        )


    async def route(
        self, url: URLMatch, handler: RouteHandlerCallback, times: int = None
    ) -> None:
        self._routes.insert(
            0,
            RouteHandler(
                self._base_url,
                url,
                handler,
                True if self._dispatcher_fiber else False,
                times,
            ),
        )
        await self._update_interception_patterns()

    @property
    def request(self) -> "APIRequestContext":
        return self._request


    async def close(self, reason: str = None) -> None:
        if self._closing_or_closed:
            return
        self._close_reason = reason
        self._closing_or_closed = True

        await self.request.dispose(reason=reason)

        async def _inner_close() -> None:
            for har_id, params in self._har_recorders.items():
                har = cast(
                    Artifact,
                    from_channel(
                        await self._channel.send("harExport", None, {"harId": har_id})
                    ),
                )
                # Server side will compress artifact if content is attach or if file is .zip.
                is_compressed = params.get("content") == "attach" or params[
                    "path"
                ].endswith(".zip")
                need_compressed = params["path"].endswith(".zip")
                if is_compressed and not need_compressed:
                    tmp_path = params["path"] + ".tmp"
                    await har.save_as(tmp_path)
                    await self._connection.local_utils.har_unzip(
                        zipFile=tmp_path, harFile=params["path"]
                    )
                else:
                    await har.save_as(params["path"])
                await har.delete()

        await self._channel._connection.wrap_api_call(_inner_close, True)
        await self._channel.send("close", None, {"reason": reason})
        await self._closed_future