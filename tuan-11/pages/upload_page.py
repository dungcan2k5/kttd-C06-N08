"""
Page Object cho tính năng File Upload (/upload) - Tuần 11 (`tuan-11/pages/upload_page.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

from locators import UploadLocators
from pages.base_page import BasePage


class UploadPage(BasePage):
    """Triển khai các phương thức POM cho trang /upload (Tuần 8)."""

    URL = "https://the-internet.herokuapp.com/upload"

    def open_upload_page(self):
        """Mở trang /upload."""
        return self.open(self.URL)

    def select_file(self, file_path):
        """Truyền đường dẫn file vào thẻ input[type='file']."""
        file_input = self.find_present(UploadLocators.FILE_INPUT)
        file_input.send_keys(str(file_path))
        return self

    def submit_upload(self):
        """Nhấn nút Upload (#file-submit)."""
        self.click(UploadLocators.SUBMIT_BUTTON)
        return self

    def upload_file(self, file_path):
        """Thực hiện chọn file và nhấn Upload."""
        self.select_file(file_path)
        self.submit_upload()
        return self

    def get_result_heading(self):
        """Lấy tiêu đề kết quả sau khi upload."""
        return self.get_text(UploadLocators.RESULT_HEADING)

    def get_uploaded_filename(self):
        """Lấy tên tệp đã tải lên (#uploaded-files)."""
        return self.get_text(UploadLocators.UPLOADED_FILES)

    def wait_for_empty_upload_error(self):
        """Chờ và lấy thông báo lỗi khi nhấn Upload mà không chọn tệp."""
        self.wait.until(
            lambda d: "Internal Server Error" in d.find_element(*UploadLocators.PAGE_BODY).text
            or "No file was chosen" in d.find_element(*UploadLocators.PAGE_BODY).text
        )
        return self.driver.find_element(*UploadLocators.PAGE_BODY).text
