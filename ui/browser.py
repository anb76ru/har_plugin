
from typing import Literal, Union, Any, Generator, Coroutine, Optional, Pattern
import pathlib
from har_plugin.sync_base import ImplToApiMapping
import asyncio
import inspect
import traceback
import greenlet
from har_plugin.error import Error
from har_plugin.sync_api.sync_base import SyncContextManager
from har_plugin.impl.browser_context import BrowserContext as ChannelOwner

class BrowsingContext(SyncContextManager):
    """Работа с браузерными контекстами"""

    def __init__(self, driver):
        self.driver = driver

        self.impl_obj = ChannelOwner


class Browser:
    def __init__(self, driver=None):
        self.driver = driver
        if self.driver:
            self.context = BrowsingContext(self.driver)

    def open(self, url):

        self.driver.get(url)

    def close(self):
        self.driver.close()

    def quit(self):
        self.driver.quit()
