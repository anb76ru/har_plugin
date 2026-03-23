from ui.browser import *
from ui.run_browser import RunBrowser

driver = RunBrowser().run_chrome()

browser = Browser(driver)
context = browser.context
context.route_from_har(
            "output.har",
            update=True,
            update_content="embed",
            update_mode='full'
)
browser.open('http://yandex.ru')
browser.open('http://vk.com')
browser.open('http://saby.ru')

context.har_recorder.close()
browser.quit()
