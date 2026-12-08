"""
Bộ kiểm thử POM cho tính năng Đăng nhập (/login) - Tuần 11 (`tuan-11/test_login.py`).
Phụ trách: Phùng Dũng (dungcan2k5 - Issue #79).

Sử dụng `LoginPage` (`tuan-11/pages/login_page.py`), `LoginLocators` (`tuan-11/locators.py`)
và fixture `driver` dùng chung trong `tuan-11/conftest.py`.
Không chứa raw locator, không gọi trực tiếp `find_element`, không dùng `time.sleep()`.
"""

import pytest
from pages.login_page import LoginPage

# Thông tin đăng nhập hợp lệ (valid credentials)
USERNAME = "tomsmith"
PASSWORD = "SuperSecretPassword!"


def test_login_valid_credentials(driver):
    """
    TC01: Kiểm thử đăng nhập thành công với thông tin hợp lệ.
    Mục tiêu: Xác nhận trang /login chấp nhận đúng tài khoản,
    chuyển hướng sang trang bảo mật và hiển thị thông báo thành công.
    """
    login_page = LoginPage(driver)

    # 1. Mở trang đăng nhập và đăng nhập với tài khoản hợp lệ
    login_page.open_login_page()
    login_page.login(USERNAME, PASSWORD)

    # 2. Kiểm tra chuyển hướng sang khu vực bảo mật `/secure`
    assert login_page.is_on_secure_area(), (
        f"Chuyển hướng thất bại: URL hiện tại là '{login_page.get_current_url()}', "
        "kỳ vọng chứa '/secure'"
    )

    # 3. Kiểm tra thông báo flash hiển thị đúng nội dung thành công
    flash_text = login_page.get_flash_message()
    assert "You logged into a secure area!" in flash_text, (
        f"Flash message không đúng: '{flash_text}'"
    )


def test_login_invalid_password(driver):
    """
    TC02: Kiểm thử đăng nhập thất bại với mật khẩu sai.
    Mục tiêu: Đảm bảo hệ thống từ chối mật khẩu không đúng và hiển thị
    thông báo lỗi "Your password is invalid!".
    """
    login_page = LoginPage(driver)

    # 1. Mở trang đăng nhập và nhập đúng username nhưng sai mật khẩu
    login_page.open_login_page()
    login_page.login(USERNAME, "WrongPassword123!")

    # 2. Kiểm tra thông báo lỗi mật khẩu
    error_text = login_page.get_flash_message()
    assert "Your password is invalid!" in error_text, (
        f"Kỳ vọng thấy lỗi 'Your password is invalid!' nhưng nhận được: '{error_text}'"
    )


def test_login_invalid_username(driver):
    """
    TC03: Kiểm thử đăng nhập thất bại với username không tồn tại.
    Mục tiêu: Xác nhận hệ thống hiển thị thông báo lỗi "Your username is invalid!".
    """
    login_page = LoginPage(driver)

    # 1. Mở trang đăng nhập và nhập username không tồn tại
    login_page.open_login_page()
    login_page.login("this_user_does_not_exist_123", "AnyRandomPassword123!")

    # 2. Kiểm tra thông báo lỗi username
    actual_message = login_page.get_flash_message()
    assert "Your username is invalid!" in actual_message, (
        f"Thông báo lỗi không đúng: '{actual_message}'"
    )


def test_login_empty_credentials(driver):
    """
    TC04 (Negative): Kiểm thử đăng nhập khi bỏ trống cả username và password.
    Mục tiêu: Đảm bảo hệ thống từ chối đăng nhập, giữ nguyên ở trang /login
    và hiển thị thông báo lỗi "Your username is invalid!".
    """
    login_page = LoginPage(driver)

    # 1. Mở trang đăng nhập và nhấn Login với hai ô bỏ trống
    login_page.open_login_page()
    login_page.login("", "")

    # 2. Kiểm tra vẫn ở trang /login và hiển thị đúng thông báo lỗi
    actual_message = login_page.get_flash_message()
    assert login_page.is_on_login_page(), (
        f"Kỳ vọng vẫn ở '/login' nhưng URL hiện tại là '{login_page.get_current_url()}'"
    )
    assert "Your username is invalid!" in actual_message, (
        f"Thông báo lỗi không đúng: '{actual_message}'"
    )


def test_login_empty_password(driver):
    """
    TC05 (Negative): Kiểm thử đăng nhập khi nhập đúng username nhưng bỏ trống password.
    Mục tiêu: Đảm bảo hệ thống không cho đăng nhập, giữ nguyên ở trang /login
    và hiển thị thông báo lỗi "Your password is invalid!".
    """
    login_page = LoginPage(driver)

    # 1. Mở trang đăng nhập, nhập username hợp lệ và bỏ trống password
    login_page.open_login_page()
    login_page.login(USERNAME, "")

    # 2. Kiểm tra vẫn ở trang /login và hiển thị đúng thông báo lỗi
    actual_message = login_page.get_flash_message()
    assert login_page.is_on_login_page(), (
        f"Kỳ vọng vẫn ở '/login' nhưng URL hiện tại là '{login_page.get_current_url()}'"
    )
    assert "Your password is invalid!" in actual_message, (
        f"Thông báo lỗi không đúng: '{actual_message}'"
    )


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])
