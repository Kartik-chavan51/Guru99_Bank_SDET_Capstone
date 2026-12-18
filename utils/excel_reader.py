"""Excel test-data reader. Credentials are read from TestData.xlsx."""
from pathlib import Path
from openpyxl import load_workbook

class ExcelReader:
    @staticmethod
    def read_login_credentials(file_path=None):
        """Return the single login credential as {'user_id': ..., 'password': ...}."""
        project_root = Path(__file__).resolve().parents[1]
        excel_path = Path(file_path) if file_path else project_root / "TestData.xlsx"

        if not excel_path.exists():
            raise FileNotFoundError(
                f"Test data file not found: {excel_path}. Keep TestData.xlsx in the project root."
            )

        workbook = load_workbook(excel_path, data_only=True, read_only=True)
        try:
            sheet = workbook.active
            headers = [str(cell.value).strip() if cell.value is not None else ""
                       for cell in sheet[1]]
            required = {"User ID", "Password"}
            if not required.issubset(set(headers)):
                raise ValueError(
                    "Excel row 1 must contain the exact headers 'User ID' and 'Password'."
                )

            user_col = headers.index("User ID") + 1
            password_col = headers.index("Password") + 1
            user_id = sheet.cell(row=2, column=user_col).value
            password = sheet.cell(row=2, column=password_col).value

            if not user_id or not password:
                raise ValueError(
                    "Login credentials are missing. Generate credentials on the Guru99 site "
                    "and enter the User ID and Password in row 2 of TestData.xlsx."
                )

            user_id, password = str(user_id).strip(), str(password).strip()
            if user_id.lower().startswith("replace") or password.lower().startswith("replace"):
                raise ValueError(
                    "Replace the sample values in TestData.xlsx with your generated Guru99 credentials."
                )
            return {"user_id": user_id, "password": password}
        finally:
            workbook.close()
