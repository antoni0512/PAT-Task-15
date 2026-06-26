from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Page Object Model class for OrangeHRM login page.
    """

    USERNAME_INPUT = (By.XPATH, "//input[@name='username']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")
    REQUIRED_MESSAGE = (By.XPATH, "//span[text()='Required']")

    def enter_username(self, username):
        """
        Enter username in username input box.
        """
        self.enter_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        """
        Enter password in password input box.
        """
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        """
        Click login button.
        """
        self.click_element(self.LOGIN_BUTTON)

    def login_to_orangehrm(self, username, password):
        """
        Perform login action using username and password.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def is_login_successful(self):
        """
        Verify successful login by checking Dashboard page.
        """
        return self.is_element_visible(self.DASHBOARD_HEADER)

    def is_login_failed(self):
        """
        Verify failed login by checking error or required message.
        """
        return (
            self.is_element_visible(self.ERROR_MESSAGE)
            or self.is_element_visible(self.REQUIRED_MESSAGE)
        )