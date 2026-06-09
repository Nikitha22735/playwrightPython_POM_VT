from playwright.sync_api import sync_playwright, Page, expect
import pytest

from pages.homePage import homePage
from pages.loginPage import loginPage

@pytest.mark.login
def test_validateLogin(page: Page):
    page.goto("https://www.amazon.in/")
    page.wait_for_timeout(3000)
    homePageObj = homePage(page)
    loginPageobj = loginPage(page)
    homePageObj.clickOnaccountsNdListBtn()
    expect(page).to_have_title("Amazon Sign-In", timeout=20000)
    loginPageobj.enterEmailOrMobileNum("trainingplaywright@gmail.com")
    loginPageobj.clickOnContinueBtn()
    loginPageobj.enterPassword("Welcome@04")
    loginPageobj.clickOnSignInBtn()
