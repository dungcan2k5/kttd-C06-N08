"""
Page Object cho tính năng Đăng nhập (/login) - Tuần 11 (`tuan-11/pages/login_page.py`).
Phụ trách: Phùng Dũng (dungcan2k5 - Issue #79).
"""

from pages.base_page import BasePage


class LoginPage(BasePage):
    """TODO: dungcan2k5 - Đóng gói các thao tác nghiệp vụ trên trang /login."""

    URL = "https://the-internet.herokuapp.com/login"

    def open_login_page(self):
        pass

    def enter_username(self, username):
        pass

    def enter_password(self, password):
        pass

    def click_login(self):
        pass

    def login(self, username, password):
        pass

    def get_flash_message(self):
        pass

    def is_on_secure_area(self):
        pass

    def is_on_login_page(self):
        pass
