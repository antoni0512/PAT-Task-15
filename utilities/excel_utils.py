from openpyxl import load_workbook
from datetime import datetime


class ExcelUtils:
    """
    ExcelUtils handles reading test data from Excel
    and writing test results back into Excel.
    """

    def __init__(self, file_path):
        self.file_path = file_path
        self.workbook = load_workbook(self.file_path)
        self.sheet = self.workbook.active

    def get_login_data(self):
        """
        Read login test data from Excel file.
        Returns a list of dictionaries.
        """
        test_data = []

        for row in range(2, self.sheet.max_row + 1):
            test_case = {
                "row": row,
                "test_id": self.sheet.cell(row=row, column=1).value,
                "username": self.sheet.cell(row=row, column=2).value,
                "password": self.sheet.cell(row=row, column=3).value,
                "tester": self.sheet.cell(row=row, column=6).value
            }
            test_data.append(test_case)

        return test_data

    def write_test_result(self, row, result):
        """
        Write date, time, and test result back into Excel.
        """
        now = datetime.now()

        self.sheet.cell(row=row, column=4).value = now.strftime("%d-%m-%Y")
        self.sheet.cell(row=row, column=5).value = now.strftime("%H:%M:%S")
        self.sheet.cell(row=row, column=7).value = result

        self.workbook.save(self.file_path)