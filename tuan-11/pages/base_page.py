"""
Lớp nền BasePage cho kiến trúc Page Object Model (POM) - Tuần 11 (`tuan-11/pages/base_page.py`).
Phụ trách: Phùng Dũng (dungcan2k5 - Issue #79).
"""


class BasePage:
    """
    TODO: dungcan2k5 - Xây dựng lớp cơ sở bọc WebDriverWait, click, get_text,
    nhập liệu và các hàm hỗ trợ truy cập Shadow DOM (`shadow_root`).
    Tuyệt đối không dùng `time.sleep()`.
    """

    def __init__(self, driver, timeout=10):
        pass

    def open(self, url):
        pass

    def find(self, locator):
        pass

    def find_all(self, locator):
        pass

    def find_present(self, locator):
        pass

    def click(self, locator):
        pass

    def type_text(self, locator, text, clear_first=True):
        pass

    def get_text(self, locator):
        pass

    def get_current_url(self):
        pass

    def wait_for_url_contains(self, substring):
        pass

    def get_shadow_root(self, host_locator):
        pass

    def find_in_shadow_root(self, host_locator, inner_css_selector):
        pass

    def find_all_in_shadow_root(self, host_locator, inner_css_selector):
        pass

    def get_shadow_text(self, host_locator, inner_css_selector):
        pass

    def take_screenshot(self, filepath):
        pass
