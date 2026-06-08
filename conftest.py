import allure
import pytest


from playwright.sync_api import sync_playwright, Page


@pytest.fixture(scope="function")
def commn():
    print("precondition")
    yield
    print("post condition")


# @pytest.fixture(scope="function")
# def page():
#     with sync_playwright() as p:
#         browser = p.chromium.launch()
#         context = browser.new_context()
#         page = context.new_page()
#         yield page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield             ## execute teh testcase
    report = outcome.get_result()

    if report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(),
                name= "failedSS",
                attachment_type=allure.attachment_type.PNG
            )