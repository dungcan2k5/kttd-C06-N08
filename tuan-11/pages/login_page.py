"""
Page Object cho tính năng Đăng nhập (/login) - Tuần 11 (`tuan-11/pages/login_page.py`).
Phụ trách: Phùng Dũng (dungcan2k5 - Issue #79).
"""

from locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Đóng gói toàn bộ thao tác nghiệp vụ và trạng thái của trang Đăng nhập (`/login`).
    Tách biệt hoàn toàn locator (`LoginLocators`) khỏi kịch bản kiểm thử (`tuan-11/test_login.py`).
    """

    URL = "https://the-internet.herokuapp.com/login"

    def open_login_page(self):
        """Mở trang đăng nhập `/login`."""
        return self.open(self.URL)

    def enter_username(self, username):
        """Nhập tên đăng nhập vào ô username."""
        self.type_text(LoginLocators.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        """Nhập mật khẩu vào ô password."""
        self.type_text(LoginLocators.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        """Nhấn nút Login để gửi biểu mẫu đăng nhập."""
        self.click(LoginLocators.LOGIN_BUTTON)
        return self

    def login(self, username="", password=""):
        """Thực hiện trọn quy trình nhập thông tin tài khoản và nhấn Login."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def get_flash_message(self):
        """Chờ thông báo flash hiển thị và trả về nội dung văn bản."""
        return self.get_text(LoginLocators.FLASH_MESSAGE)

    def is_on_secure_area(self):
        """Chờ chuyển hướng thành công tới `/secure` và xác nhận URL."""
        self.wait_for_url_contains("/secure")
        return "/secure" in self.get_current_url()

    def is_on_login_page(self):
        """Kiểm tra trình duyệt vẫn đang ở trang `/login`."""
        return "/login" in self.get_current_url()
