"""Run with Python, Playwright and Chromium."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page(offline=True)
    page.set_default_timeout(3000)
    page.route("https://leaf.test/", lambda route: route.fulfill(
        path=Path(__file__).with_name("index.html"), content_type="text/html"))
    page.goto("https://leaf.test/")
    result = page.locator("#result")
    assert "JSON Leaf" in result.text_content()
    page.fill("#source", '{"a":1,}')
    assert page.is_disabled("#save") and not result.text_content()
    raw = r'{"a":12345678901234567890,"a":[{},[],1.00e+2,"a \" b",true,null]}'
    page.set_input_files("#file", dict(name="input.json", mimeType="application/json",
                                        buffer=raw.encode()))
    page.wait_for_selector("#save:enabled")
    page.select_option("#mode", "4")
    assert '\n    "a": ' in result.text_content()
    page.select_option("#mode", "0")
    assert result.text_content() == raw
    with page.expect_download() as download:
        page.click("#save")
    assert Path(download.value.path()).read_text() == raw
    page.set_viewport_size({"width": 375, "height": 812})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.click("#clear")
    assert page.is_disabled("#copy")
    browser.close()
    print("PASS")
