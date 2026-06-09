import allure
from playwright.sync_api import sync_playwright, Page, expect

class homePage:
    def __init__(self,page):
        self.seacrhBox = page.locator("input#twotabsearchtextbox")
        self.searchBtn = page.locator("#nav-search-submit-button")
        self.settingBtn = page.locator("#nav-packard-glow-loc-icon")
        self.accountsNdList = page.locator("//span[contains(text(),'Account & Lists')]")


    @allure.step("Validate the visibility of search box")
    def validateTheVisibilityOfSearchBox(self):
        expect.soft(self.seacrhBox).to_be_visible()


    @allure.step("Enter the product name in search box")
    def enterProductInSearchBox(self, product):
        self.seacrhBox.fill(product)

    @allure.step("Click on search icon")
    def clickOnSearchicon(self):
        self.searchBtn.click()

    @allure.step("Search a product on Amazon")
    def searchAProduct(self,product):
        self.enterProductInSearchBox(product)
        self.clickOnSearchicon()

    @allure.step("Validate the visibility of setting button")
    def validateTheVisibilityOfSettingBtn(self):
        expect(self.settingBtn).to_be_visible()


    @allure.step("Click on accountsNdList button")
    def clickOnaccountsNdListBtn(self):
        self.accountsNdList.click()