import allure
from playwright.sync_api import sync_playwright, Page, expect
import pytest

from pages.homePage import homePage

@pytest.mark.reg
def test_validate_the_ui_of_home_screen(page: Page):
    @allure.step("Navigate to Amazon home page")
    def naviagetionToHomePage():
        page.goto("https://www.amazon.in/")
        page.wait_for_timeout(3000)
    naviagetionToHomePage()
    # assert page.title() == "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in"
    # expect(page).to_have_title("Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in")
    # expect(page).to_have_url()
    # expect(page.locator("input#twotabsearchtextbox")).not_to_be_visible(timeout=20000)
    homePageObj = homePage(page)
    homePageObj.validateTheVisibilityOfSettingBtn()
    print(page.title())
    
    