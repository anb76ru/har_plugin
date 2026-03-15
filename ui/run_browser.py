from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class RunBrowser:
    def __init__(self):
        self.driver = None

    def run_chrome(self):
        options = Options()
        options.add_argument("--remote-debugging-port=9222")
        self.driver = webdriver.Chrome(options=options)
        return self.driver
