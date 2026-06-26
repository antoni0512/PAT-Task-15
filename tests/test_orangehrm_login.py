import os
import pytest

from utilities.driver_factory import DriverFactory
from utilities.excel_utils import ExcelUtils
from pages.login_page import LoginPage


class TestOrangeHRMLogin:
    """
    Test class for OrangeHRM login using Data Driven Testing.
    """

    URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    EXCEL_PATH = os.path.join(BASE_DIR, "test_data", "login_data.xlsx")

    excel = ExcelUtils(EXCEL_PATH)
    login_test_data = excel.get_login_data()

    def setup_method(self):
        """
        Launch browser before each test case.
        """
        self.driver = DriverFactory.get_driver()
        self.login_page = LoginPage(self.driver)

    def teardown_method(self):
        """
        Close browser after each test case.
        """
        self.driver.quit()

    @pytest.mark.parametrize("data", login_test_data)
    def test_login_using_excel_data(self, data):
        """
        Login to OrangeHRM using username and password from Excel.
        Write Passed or Failed result into Excel.
        """
        self.login_page.open_url(self.URL)

        username = data["username"] if data["username"] is not None else ""
        password = data["password"] if data["password"] is not None else ""

        self.login_page.login_to_orangehrm(username, password)

        if username == "Admin" and password == "admin123":
            if self.login_page.is_login_successful():
                result = "Passed"
            else:
                result = "Failed"
        else:
            if self.login_page.is_login_failed():
                result = "Passed"
            else:
                result = "Failed"

        self.excel.write_test_result(data["row"], result)

        assert result == "Passed", f"Test failed for Test ID: {data['test_id']}"