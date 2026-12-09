"""
Bộ kiểm thử POM cho tính năng Shadow DOM (/shadowdom) - Tuần 11 (`tuan-11/test_shadow_dom.py`).
Phụ trách: Lê Thị Nga (Nga Thi Le - Issue #82).
"""

from pages.shadow_dom_page import ShadowDomPage
from locators import ShadowDomLocators


def test_shadow_dom_primary_text_pom(driver):
    """Kiểm thử Shadow DOM positive dùng ShadowDomPage."""
    page = ShadowDomPage(driver)
    page.open_shadow_dom_page()

    assert page.get_heading_text() == "Simple template"
    assert len(page.get_shadow_hosts()) == 2
    assert len(page.get_slot_elements(host_index=0)) >= 1
    assert "My default text" in page.get_primary_shadow_text()

    secondary_items = page.get_secondary_shadow_items()
    assert "Let's have some different text!" in secondary_items
    assert "In a list!" in secondary_items


def test_shadow_dom_isolation_negative_pom(driver):
    """Kiểm thử Shadow DOM negative dùng ShadowDomPage."""
    page = ShadowDomPage(driver)
    page.open_shadow_dom_page()

    # Truy cập trực tiếp phần tử nội bộ của Shadow Root từ DOM bên ngoài phải trả về rỗng
    direct_named_slots = page.find_elements_directly_without_shadow_root(
        ShadowDomLocators.INNER_TEXT_CSS
    )
    direct_all_slots = page.find_elements_directly_without_shadow_root(
        ShadowDomLocators.INNER_SLOT_CSS
    )

    assert len(direct_named_slots) == 0
    assert len(direct_all_slots) == 0
