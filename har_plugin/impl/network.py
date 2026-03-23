import asyncio
from typing import Optional, cast, Dict, TYPE_CHECKING
from har_plugin.impl.connection import ChannelOwner

if TYPE_CHECKING:  # pragma: no cover
    from har_plugin.impl.browser_context import BrowserContext


class Route(ChannelOwner):
    def __init__(
        self, parent: ChannelOwner, type: str, guid: str, initializer: Dict
    ) -> None:
        super().__init__(parent, type, guid, initializer)
        self._handling_future: Optional[asyncio.Future["bool"]] = None
        self._context: "BrowserContext" = cast("BrowserContext", None)
        self._did_throw = False