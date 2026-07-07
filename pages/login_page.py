from Sauce_demo_Framework.pages.base_page import BasePage
class LoginPage(BasePage):
    username = ("id", "user-name")
    password = ("id", "password")
    login_btn = ("id", "login-button")
    def enter_username(self,username):
        self.enter_data(self.username,username)
    def enter_password(self,password):
        self.enter_data(self.password,password)
    def click_btn(self):
        self.click(self.login_btn)
