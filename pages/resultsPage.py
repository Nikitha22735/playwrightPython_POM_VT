import allure
from playwright.sync_api import sync_playwright, Page, expect

class resultsPage:
    def __init__(self, page: Page):
        self.page = page
        # def self.addTocart(product)
        self.addTocart =lambda product: page.locator(f"(//h2[contains(@aria-label,'{product}')]/ancestor::div[@class='a-section a-spacing-small a-spacing-top-small']//button[@aria-label='Add to cart'])[1]")
        self.cartBtn = page.locator("#nav-cart-count")
    @allure.step("Click on add to cart button for the product {item}")
    def clickOnAddTocart(self,item):
        self.addTocart(item).click()
    @allure.step("Get the count of items in cart")
    def getTheItemsCount(self):
        count = self.cartBtn.text_content()
        return int(count)