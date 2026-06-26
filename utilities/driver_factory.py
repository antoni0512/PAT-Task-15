from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class DriverFactory:
    """
    DriverFactory is responsible for creating and returning
    the Chrome WebDriver instance.
    """

    @staticmethod
    def get_driver():
        try:
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument("--start-maximized")
            chrome_options.add_argument("--disable-notifications")

            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=chrome_options
            )

            return driver

        except Exception as error:
            print(f"Browser launch failed: {error}")
            raise