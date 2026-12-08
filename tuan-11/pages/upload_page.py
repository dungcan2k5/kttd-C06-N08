"""
Page Object cho tính năng File Upload (/upload) - Tuần 11 (`tuan-11/pages/upload_page.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

from pages.base_page import BasePage


class UploadPage(BasePage):
    """TODO: ismehwngg - Triển khai các phương thức POM cho trang /upload (Tuần 8)."""

    URL = "https://the-internet.herokuapp.com/upload"

    def open_upload_page(self):
        """TODO: ismehwngg - Mở trang /upload."""
        pass

    def select_file(self, file_path):
        """TODO: ismehwngg - Truyền đường dẫn file vào thẻ input[type='file']."""
        pass

    def submit_upload(self):
        """TODO: ismehwngg - Nhấn nút Upload (#file-submit)."""
        pass

    def upload_file(self, file_path):
        """TODO: ismehwngg - Thực hiện chọn file và nhấn Upload."""
        pass

    def get_result_heading(self):
        """TODO: ismehwngg - Lấy tiêu đề kết quả sau khi upload."""
        pass

    def get_uploaded_filename(self):
        """TODO: ismehwngg - Lấy tên tệp đã tải lên (#uploaded-files)."""
        pass
