from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """
    BasePage contains reusable Selenium methods.
    Explicit Wait and Expected Conditions are used here.
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_url(self, url):
        """
        Opens the application URL.
        """
        try:
            self.driver.get(url)
        except Exception as error:
            print(f"Unable to open URL: {error}")
            raise

    def wait_for_visibility(self, locator):
        """
        Wait until an element is visible.
        """
        try:
            return self.wait.until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            print(f"Element not visible: {locator}")
            raise

    def wait_for_clickable(self, locator):
        """
        Wait until an element is clickable.
        """
        try:
            return self.wait.until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            print(f"Element not clickable: {locator}")
            raise

    def enter_text(self, locator, text):
        """
        Clear input box and enter text.
        """
        element = self.wait_for_visibility(locator)
        element.clear()
        element.send_keys(text)

    def click_element(self, locator):
        """
        Click an element using explicit wait.
        """
        element = self.wait_for_clickable(locator)
        element.click()

    def is_element_visible(self, locator):
        """
        Check whether an element is visible.
        """
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, text):
        """
        Wait until current URL contains given text.
        """
        try:
            self.wait.until(EC.url_contains(text))
            return True
        except TimeoutException:
            return False