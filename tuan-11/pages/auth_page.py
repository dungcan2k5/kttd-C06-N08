"""
Page Object cho tính năng Basic/Digest Auth (/basic_auth, /digest_auth) - Tuần 11 (`tuan-11/pages/auth_page.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

import json
from locators import AuthLocators
from pages.base_page import BasePage


class AuthPage(BasePage):
    """Triển khai các phương thức POM cho trang xác thực (Tuần 9)."""

    BASE_HOST = "the-internet.herokuapp.com"

    def open_with_credentials(self, endpoint, username, password):
        """Điều hướng tới endpoint với thông tin xác thực trong URL."""
        url = f"https://{username}:{password}@{self.BASE_HOST}/{endpoint}"
        return self.open(url)

    def get_heading_text(self):
        """Lấy tiêu đề xác nhận đăng nhập thành công."""
        return self.get_text(AuthLocators.HEADING)

    def get_success_message(self):
        """Lấy thông báo xác nhận đăng nhập thành công."""
        return self.get_text(AuthLocators.SUCCESS_MESSAGE)

    def get_http_statuses(self, endpoint):
        """Đọc danh sách mã HTTP status của endpoint từ Chrome Performance Log."""
        statuses = []
        for entry in self.driver.get_log("performance"):
            message = json.loads(entry["message"])["message"]
            if message.get("method") == "Network.responseReceived":
                response = message.get("params", {}).get("response", {})
                if f"/{endpoint}" in response.get("url", ""):
                    statuses.append(response.get("status"))
        return statuses
