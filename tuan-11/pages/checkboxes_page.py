"""
Page Object cho tính năng Tuần 6–7 (/checkboxes) - Tuần 11 (`tuan-11/pages/checkboxes_page.py`).
Phụ trách: Ngô Quyết Thắng (nqthang05 - Issue #80).
"""

from selenium.webdriver.support import expected_conditions as EC
from locators import CheckboxesLocators
from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    """Triển khai các phương thức POM cho trang /checkboxes - Ngô Quyết Thắng (nqthang05)."""

    URL = "https://the-internet.herokuapp.com/checkboxes"

    _CHECKBOX_LOCATORS = {
        0: CheckboxesLocators.CHECKBOX_1,
        1: CheckboxesLocators.CHECKBOX_2,
    }

    def __init__(self, driver, base_url=None, timeout=10):
        super().__init__(driver, timeout=timeout)
        self.url = f"{base_url.rstrip('/')}/checkboxes" if base_url else self.URL

    def open_checkboxes_page(self):
        """Mở trang /checkboxes và chờ các phần tử checkbox hiển thị."""
        self.open(self.url)
        self.find_all(CheckboxesLocators.ALL_CHECKBOXES)
        return self

    def get_checkboxes(self):
        """Lấy danh sách các phần tử checkbox bằng locator từ tuan-11/locators.py."""
        return self.find_all(CheckboxesLocators.ALL_CHECKBOXES)

    def toggle_checkbox(self, index):
        """Click đổi trạng thái checkbox theo chỉ số (0-based)."""
        if index in self._CHECKBOX_LOCATORS:
            self.click(self._CHECKBOX_LOCATORS[index])
            return

        checkboxes = self.get_checkboxes()
        if index < 0 or index >= len(checkboxes):
            raise IndexError(f"Chỉ số checkbox không hợp lệ: {index}")
        self.wait.until(EC.element_to_be_clickable(checkboxes[index])).click()

    def is_checkbox_selected(self, index):
        """Trả về trạng thái đã chọn hay chưa của checkbox theo chỉ số (0-based)."""
        if index in self._CHECKBOX_LOCATORS:
            return self.find(self._CHECKBOX_LOCATORS[index]).is_selected()

        checkboxes = self.get_checkboxes()
        if index < 0 or index >= len(checkboxes):
            raise IndexError(f"Chỉ số checkbox không hợp lệ: {index}")
        return checkboxes[index].is_selected()

    def refresh_page(self):
        """Tải lại trang và chờ danh sách checkbox sẵn sàng để kiểm tra trạng thái."""
        self.driver.refresh()
        self.find_all(CheckboxesLocators.ALL_CHECKBOXES)
        return self