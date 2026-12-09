"""
Page Object cho tính năng Shadow DOM (/shadowdom) - Tuần 11 (`tuan-11/pages/shadow_dom_page.py`).
Phụ trách: Lê Thị Nga (Nga Thi Le - Issue #82).
"""

from pages.base_page import BasePage
from locators import ShadowDomLocators


class ShadowDomPage(BasePage):
    """Đóng gói tương tác `/shadowdom` và shadow root selectors."""

    URL = "https://the-internet.herokuapp.com/shadowdom"

    def open_shadow_dom_page(self):
        """Mở trang /shadowdom."""
        return self.open(self.URL)

    def get_heading_text(self):
        """Lấy tiêu đề trang /shadowdom."""
        return self.get_text(ShadowDomLocators.HEADING)

    def get_shadow_hosts(self):
        """Lấy toàn bộ shadow host `my-paragraph`."""
        return self.find_all_present(ShadowDomLocators.SHADOW_HOSTS)

    def get_primary_shadow_text(self):
        """Lấy văn bản bên trong shadow root đầu tiên."""
        return self.get_shadow_text(
            ShadowDomLocators.FIRST_SHADOW_HOST,
            ShadowDomLocators.INNER_TEXT_CSS,
        )

    def get_slot_elements(self, host_index=0):
        """Lấy các phần tử <slot> bên trong shadow root theo chỉ số host."""
        hosts = self.get_shadow_hosts()
        shadow_root = hosts[host_index].shadow_root
        return shadow_root.find_elements("css selector", ShadowDomLocators.INNER_SLOT_CSS)

    def get_secondary_shadow_items(self):
        """Lấy danh sách nội dung thẻ <li> được truyền vào slot của shadow host thứ hai."""
        hosts = self.get_shadow_hosts()
        items = hosts[1].find_elements("css selector", ShadowDomLocators.INNER_LIST_ITEMS_CSS)
        return [item.text.strip() for item in items]

    def find_elements_directly_without_shadow_root(self, inner_css_selector):
        """
        Dùng cho negative test: thử tìm trực tiếp phần tử nội bộ của Shadow DOM
        từ document gốc (không đi qua `shadow_root`) để kiểm chứng tính cô lập.
        """
        return self.driver.find_elements("css selector", inner_css_selector)