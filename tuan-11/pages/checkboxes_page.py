"""
Page Object cho tính năng Tuần 6–7 (/checkboxes) - Tuần 11 (`tuan-11/pages/checkboxes_page.py`).
Phụ trách: Ngô Quyết Thắng (nqthang05 - Issue #80).
"""

from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    """TODO: nqthang05 - Triển khai các phương thức POM cho trang /checkboxes."""

    URL = "https://the-internet.herokuapp.com/checkboxes"

    def open_checkboxes_page(self):
        """TODO: nqthang05 - Mở trang /checkboxes."""
        pass

    def get_checkboxes(self):
        """TODO: nqthang05 - Lấy danh sách các phần tử checkbox bằng locator từ tuan-11/locators.py."""
        pass

    def toggle_checkbox(self, index):
        """TODO: nqthang05 - Click đổi trạng thái checkbox theo chỉ số (0-based)."""
        pass

    def is_checkbox_selected(self, index):
        """TODO: nqthang05 - Trả về trạng thái đã chọn hay chưa của checkbox."""
        pass

    def refresh_page(self):
        """TODO: nqthang05 - Tải lại trang để kiểm tra tính bền vững trạng thái."""
        pass
