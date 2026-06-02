from playwright.sync_api import sync_playwright, Page, expect

class homePage:
    def __init__(self,page):
        self.seacrhBox = page.locator("input#twotabsearchtextbox")
        self.searchBtn = page.locator("#nav-search-submit-button")


    def validateTheVisibilityOfSearchBox(self):
        expect.soft(self.seacrhBox).to_be_visible()


    def enterProductInSearchBox(self, product):
        self.seacrhBox.fill(product)

    def clickOnSearchicon(self):
        self.searchBtn.click()

    def searchAProduct(self,product):
        self.enterProductInSearchBox(product)
        self.clickOnSearchicon()