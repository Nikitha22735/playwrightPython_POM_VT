from playwright.sync_api import sync_playwright, Page, expect
import pytest

from pages.homePage import homePage

@pytest.mark.reg
def test_validate_the_ui_of_home_screen(page: Page):
    page.goto("https://www.amazon.in/")
    page.wait_for_timeout(3000)   
    # assert page.title() == "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in"
    # expect(page).to_have_title("Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in")
    # expect(page).to_have_url()
    # expect(page.locator("input#twotabsearchtextbox")).not_to_be_visible(timeout=20000)
    homePageObj = homePage(page)
    expect(page.locator("#nav-packard-glow-loc-icon")).to_be_visible()
    print(page.title())
    
    