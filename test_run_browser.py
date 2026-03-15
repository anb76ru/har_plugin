from ui.browser import *
from ui.run_browser import RunBrowser

driver = RunBrowser().run_chrome()

browser = Browser(driver)

browser.open('http://yandex.ru')
browser.open('http://saby.ru')
browser.open('http://google.ru')
browser.quit()
