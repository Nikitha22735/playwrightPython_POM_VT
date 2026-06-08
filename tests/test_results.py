import allure
from playwright.sync_api import sync_playwright, Page, expect
import pytest

from pages.homePage import homePage
from pages.resultsPage import resultsPage

def test_validateTheResultsTitle(page: Page):
    page.goto("https://www.amazon.in/")
    page.wait_for_timeout(3000)   
    homePageObj = homePage(page)
    homePageObj.searchAProduct("Iphone")
    expect(page).to_have_title("Amazon.in : Iphone", timeout=20000)


@pytest.mark.results
@pytest.mark.reg
def test_validateAddTocart(page:Page):
    page.goto("https://www.amazon.in/")
    page.wait_for_timeout(3000)   
    homePageObj = homePage(page)
    homePageObj.searchAProduct("iPhone 17 Pro")
    page.wait_for_timeout(5000)
    # page.pause()
    resultspageobj = resultsPage(page)
    beforeCount = resultspageobj.getTheItemsCount()
    resultspageobj.clickOnAddTocart("iPhone 17 Pro")
    page.wait_for_timeout(5000)
    afterCount = resultspageobj.getTheItemsCount()
    @allure.step("Validate the items count in cart")
    def validateTheItemsCount():
        assert beforeCount == afterCount
    
    validateTheItemsCount()
    