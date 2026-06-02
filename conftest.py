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



def add(a,b):
     print(a+b)


add = lambda a,b : print(a+b)