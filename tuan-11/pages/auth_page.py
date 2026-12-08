"""
Page Object cho tính năng Basic/Digest Auth (/basic_auth, /digest_auth) - Tuần 11 (`tuan-11/pages/auth_page.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

from pages.base_page import BasePage


class AuthPage(BasePage):
    """TODO: ismehwngg - Triển khai các phương thức POM cho trang xác thực (Tuần 9)."""

    BASE_URL = "https://the-internet.herokuapp.com"

    def open_with_credentials(self, endpoint, username, password):
        """TODO: ismehwngg - Điều hướng tới endpoint với thông tin xác thực trong URL."""
        pass

    def get_heading_text(self):
        """TODO: ismehwngg - Lấy tiêu đề xác nhận đăng nhập thành công."""
        pass

    def get_http_statuses(self, endpoint):
        """TODO: ismehwngg - Đọc mã HTTP status từ Chrome Performance Log."""
        pass
