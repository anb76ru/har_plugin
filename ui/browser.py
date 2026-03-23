from har_plugin.har_recorder import HARRecorder


class BrowsingContext:
    """Работа с браузерными контекстами"""

    def __init__(self, driver):
        self.driver = driver
        self.har_recorder = HARRecorder()

    def route_from_har(self, har,
            update=True,
            update_content="embed",
            update_mode='full'):
        """"""

        self.har_recorder.route_from_har(
            har,
            update=update,
            update_content=update_content,
            update_mode=update_mode
        )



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
