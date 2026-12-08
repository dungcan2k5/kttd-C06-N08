"""
Lớp nền BasePage cho kiến trúc Page Object Model (POM) - Tuần 11 (`tuan-11/pages/base_page.py`).
Phụ trách: Phùng Dũng (dungcan2k5 - Issue #79).
"""

import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """
    Lớp cơ sở (BasePage) bọc toàn bộ tương tác Selenium WebDriver bằng Explicit Wait
    (`WebDriverWait` + `expected_conditions`) và cung cấp các hàm hỗ trợ Shadow DOM.
    Tuyệt đối không sử dụng `time.sleep()`.
    """

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        """Điều hướng trình duyệt tới đường dẫn URL chỉ định."""
        self.driver.get(url)
        return self

    def find(self, locator):
        """Chờ phần tử hiển thị rõ trên màn hình rồi trả về WebElement."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Chờ toàn bộ danh sách phần tử hiển thị rồi trả về danh sách WebElement."""
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def find_present(self, locator):
        """Chờ phần tử xuất hiện trong cây DOM (phù hợp với input file ẩn hoặc shadow host)."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all_present(self, locator):
        """Chờ toàn bộ phần tử xuất hiện trong cây DOM."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Chờ phần tử sẵn sàng để click (visible + enabled) rồi thực hiện click."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def type_text(self, locator, text, clear_first=True):
        """Chờ ô nhập liệu hiển thị, xóa nội dung cũ (nếu cần) rồi nhập văn bản."""
        element = self.find(locator)
        if clear_first:
            element.clear()
        if text:
            element.send_keys(text)
        return element

    def get_text(self, locator):
        """Chờ phần tử hiển thị và trả về nội dung văn bản đã loại bỏ khoảng trắng thừa."""
        return self.find(locator).text.strip()

    def get_current_url(self):
        """Trả về URL hiện tại của trình duyệt."""
        return self.driver.current_url

    def wait_for_url_contains(self, substring):
        """Chờ cho đến khi URL hiện tại chứa chuỗi con chỉ định."""
        return self.wait.until(EC.url_contains(substring))

    def get_shadow_root(self, host_locator):
        """
        Chờ phần tử Shadow Host xuất hiện trong DOM và trả về đối tượng
        Selenium 4 `.shadow_root`.
        """
        shadow_host = self.find_present(host_locator)
        return shadow_host.shadow_root

    def find_in_shadow_root(self, host_locator, inner_css_selector):
        """
        Tìm một phần tử bên trong Shadow Root bằng `By.CSS_SELECTOR` với Explicit Wait.
        Lưu ý: W3C WebDriver chỉ hỗ trợ CSS Selector bên trong ShadowRoot.
        """
        shadow_root = self.get_shadow_root(host_locator)
        return self.wait.until(
            lambda _: shadow_root.find_element(By.CSS_SELECTOR, inner_css_selector)
        )

    def find_all_in_shadow_root(self, host_locator, inner_css_selector):
        """Tìm danh sách phần tử bên trong Shadow Root bằng `By.CSS_SELECTOR` với Explicit Wait."""
        shadow_root = self.get_shadow_root(host_locator)
        return self.wait.until(
            lambda _: shadow_root.find_elements(By.CSS_SELECTOR, inner_css_selector)
        )

    def get_shadow_text(self, host_locator, inner_css_selector):
        """Lấy nội dung văn bản đã chuẩn hóa của phần tử nằm trong Shadow Root."""
        element = self.find_in_shadow_root(host_locator, inner_css_selector)
        return element.text.strip()

    def take_screenshot(self, filepath):
        """Chụp ảnh màn hình phục vụ lưu minh chứng kiểm thử."""
        directory = os.path.dirname(filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)
        self.driver.save_screenshot(filepath)
        return filepath
