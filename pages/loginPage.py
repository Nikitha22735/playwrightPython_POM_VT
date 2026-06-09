import allure


class loginPage:
    def __init__(self, page):
        self.page = page
        self.emailOrMobileNumField = page.locator("#ap_email_login")
        self.continueBtn = page.locator('//input[@type="submit"]')
        self.passwordField = page.locator("input#ap_password")
        self.signInBtn = page.locator("input#signInSubmit")


    @allure.step("Enter the email or mobile number in email or mobile number field")
    def enterEmailOrMobileNum(self, emailOrMobileNum):
        self.emailOrMobileNumField.fill(emailOrMobileNum)

    @allure.step("Click on continue button")
    def clickOnContinueBtn(self):
        self.continueBtn.click()

    @allure.step("Enter the password in password field")
    def enterPassword(self, password):
        self.passwordField.fill(password)

    @allure.step("Click on sign in button")
    def clickOnSignInBtn(self):
        self.signInBtn.click()

