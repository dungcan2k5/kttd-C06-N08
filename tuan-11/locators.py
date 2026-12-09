"""
Tập trung toàn bộ Element Locators theo mô hình Page Object Model (POM) - Tuần 11 (`tuan-11/`).

Quy ước tránh xung đột khi merge vào nhánh `week-11`:
- Mỗi thành viên chỉ điền locator vào đúng class được phân công dưới đây.
- Mọi locator dùng dạng tuple `(By.<STRATEGY>, "<selector>")`.
- File test trong `tuan-11/` tuyệt đối không chứa locator cứng hoặc gọi trực tiếp `find_element`.
"""

from selenium.webdriver.common.by import By


# =============================================================================
# ISSUE 1 (#79) - Phùng Dũng (dungcan2k5)
# Task: LoginPage locators (/login)
# =============================================================================


class LoginLocators:
    """Các locator cho trang Đăng nhập (/login) - Phùng Dũng (dungcan2k5)."""

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a.button.secondary.radius")


# =============================================================================
# ISSUE 2 (#80) - Ngô Quyết Thắng (nqthang05)
# Task: Week 6 & Week 7 feature locators (/checkboxes)
# =============================================================================


class CheckboxesLocators:
    """TODO: nqthang05 - Khai báo các locator cho tính năng Tuần 6–7 (/checkboxes)."""

    pass


# =============================================================================
# ISSUE 3 (#81) - Nguyễn Phúc Hưng (ismehwngg)
# Task: Week 8 (/upload) & Week 9 (/basic_auth, /digest_auth) locators
# =============================================================================


class UploadLocators:
    """TODO: ismehwngg - Khai báo các locator cho trang /upload (Tuần 8)."""

    pass


class AuthLocators:
    """TODO: ismehwngg - Khai báo các locator cho trang /basic_auth & /digest_auth (Tuần 9)."""

    pass


# =============================================================================
# ISSUE 4 (#82) - Lê Thị Nga (Nga Thi Le)
# Task: Week 10 Shadow DOM locators (/shadowdom)
# =============================================================================


class ShadowDomLocators:
    """Khai báo shadow host & inner shadow CSS selectors cho /shadowdom."""

    HEADING = (By.CSS_SELECTOR, "h1")
    SHADOW_HOSTS = (By.CSS_SELECTOR, "my-paragraph")
    FIRST_SHADOW_HOST = (By.CSS_SELECTOR, "my-paragraph:first-of-type")

    # Inner CSS selectors (dùng bên trong shadow_root)
    INNER_SLOT_CSS = "slot"
    INNER_TEXT_CSS = "slot[name='my-text']"
    INNER_LIST_ITEMS_CSS = "ul li"
