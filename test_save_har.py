from playwright.sync_api import sync_playwright


def record_selenium_har():

    with sync_playwright() as p:

        browser = p.chromium.connect_over_cdp("http://localhost:9222")
        contexts = browser.contexts
        print(f"📊 Найдено контекстов: {len(contexts)}")

        context = contexts[0]
        context.route_from_har(
            "output.har",
            update=True,
            update_content="embed",
            update_mode='full'
        )

        context.close()


record_selenium_har()

# d = {
#     'c1': p.chromium.connect_over_cdp("http://localhost:9222"),
#     'c2': p.chromium.connect_over_cdp("http://localhost:9223")
# }


# 1. Сначала запускаем Playwright с записью HAR
# def record_selenium_har2():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(executable_path ="C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
#                                     headless=False,
#                                     args=['--remote-debugging-port=9222']
#                                     )
#         context = browser.new_context(record_har_path='output.har')
#
#         page = context.new_page()
#
#         # 3. Подключаем Selenium к тому же браузеру
#         chrome_options = ChromeOptions()
#         chrome_options.add_experimental_option("debuggerAddress",
#                                                f"localhost:9222")
#         driver = Chrome(options=chrome_options)
#
#         # 4. Все действия через Selenium будут записаны в HAR Playwright
#         driver.get('https://yandex.ru')
#         driver.get('https://saby.ru')
#         driver.get('https://google.com')
#         # ... selenium actions ...
#
#         # 5. Сохраняем HAR
#         context.route_from_har('output.har', update=True, update_content="embed")
#         context.close()
#         browser.close()
#
#         driver.close()
#
#
# record_selenium_har2()
