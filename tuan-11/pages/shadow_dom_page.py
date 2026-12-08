"""
Page Object cho tính năng Shadow DOM (/shadowdom) - Tuần 11 (`tuan-11/pages/shadow_dom_page.py`).
Phụ trách: Lê Thị Nga (Nga Thi Le - Issue #82).
"""

from pages.base_page import BasePage


class ShadowDomPage(BasePage):
    """TODO: Nga Thi Le - Đóng gói tương tác `/shadowdom` và shadow root selectors."""

    URL = "https://the-internet.herokuapp.com/shadowdom"

    def open_shadow_dom_page(self):
        """TODO: Nga Thi Le - Mở trang /shadowdom."""
        pass

    def get_heading_text(self):
        """TODO: Nga Thi Le - Lấy tiêu đề trang /shadowdom."""
        pass

    def get_shadow_hosts(self):
        """TODO: Nga Thi Le - Lấy toàn bộ shadow host `my-paragraph`."""
        pass

    def get_primary_shadow_text(self):
        """TODO: Nga Thi Le - Lấy văn bản bên trong shadow root đầu tiên."""
        pass

    def get_slot_elements(self, host_index=0):
        """TODO: Nga Thi Le - Lấy các phần tử <slot> bên trong shadow root."""
        pass
