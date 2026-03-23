from har_plugin.impl.connection import ChannelOwner, from_channel
from typing import Dict, Union, cast
from pathlib import Path
from har_plugin.impl.helper import make_dirs_for_file
from har_plugin.impl.stream import Stream


class Artifact(ChannelOwner):
    def __init__(
        self, parent: ChannelOwner, type: str, guid: str, initializer: Dict
    ) -> None:
        super().__init__(parent, type, guid, initializer)
        self.absolute_path = initializer["absolutePath"]

    async def save_as(self, path: Union[str, Path]) -> None:
        stream = cast(
            Stream,
            from_channel(
                await self._channel.send(
                    "saveAsStream",
                    None,
                )
            ),
        )
        make_dirs_for_file(path)
        await stream.save_as(path)

    async def delete(self) -> None:
        await self._channel.send(
            "delete",
            None,
        )
