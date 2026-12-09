"""
Bộ kiểm thử POM cho tính năng Checkboxes (/checkboxes) - Tuần 11 (`tuan-11/test_checkboxes.py`).
Phụ trách: Ngô Quyết Thắng (nqthang05 - Issue #80).
"""

from pages.checkboxes_page import CheckboxesPage


def test_checkbox_happy_path_pom(driver):
    """Kiểm thử Checkboxes happy path dùng CheckboxesPage."""
    page = CheckboxesPage(driver).open_checkboxes_page()

    assert len(page.get_checkboxes()) == 2, (
        "Lỗi: Trang /checkboxes phải hiển thị đúng 2 checkbox"
    )

    # Kiểm tra trạng thái mặc định ban đầu
    assert not page.is_checkbox_selected(0), (
        "Lỗi: Checkbox 1 mặc định phải ở trạng thái chưa chọn"
    )
    assert page.is_checkbox_selected(1), (
        "Lỗi: Checkbox 2 mặc định phải ở trạng thái đã chọn"
    )

    # Thao tác click để đảo ngược trạng thái cả 2 checkbox
    page.toggle_checkbox(0)
    page.toggle_checkbox(1)

    # Kiểm tra trạng thái sau khi click
    assert page.is_checkbox_selected(0), (
        "Lỗi: Checkbox 1 thao tác click không thành công"
    )
    assert not page.is_checkbox_selected(1), (
        "Lỗi: Checkbox 2 thao tác bỏ click không thành công"
    )


def test_checkbox_double_click_pom(driver):
    """Kiểm thử click đúp (click 2 lần liên tiếp) checkbox dùng CheckboxesPage."""
    page = CheckboxesPage(driver).open_checkboxes_page()

    assert not page.is_checkbox_selected(0), (
        "Lỗi: Checkbox 1 mặc định phải ở trạng thái chưa chọn"
    )

    # Click 2 lần liên tiếp: chọn rồi bỏ chọn, đưa checkbox về lại trạng thái ban đầu
    page.toggle_checkbox(0)
    page.toggle_checkbox(0)

    assert not page.is_checkbox_selected(0), (
        "Lỗi: Click 2 lần liên tiếp phải đưa Checkbox 1 về trạng thái chưa chọn"
    )


def test_checkbox_not_persisted_after_refresh_pom(driver):
    """Kiểm thử trạng thái checkbox không lưu lại sau khi tải lại trang dùng CheckboxesPage."""
    page = CheckboxesPage(driver).open_checkboxes_page()

    # Thay đổi trạng thái cả 2 checkbox so với mặc định
    page.toggle_checkbox(0)
    page.toggle_checkbox(1)
    assert page.is_checkbox_selected(0)
    assert not page.is_checkbox_selected(1)

    # Tải lại trang và xác nhận trạng thái quay về mặc định ban đầu
    page.refresh_page()

    assert not page.is_checkbox_selected(0), (
        "Lỗi: Checkbox 1 phải trở về trạng thái chưa chọn sau khi refresh"
    )
    assert page.is_checkbox_selected(1), (
        "Lỗi: Checkbox 2 phải trở về trạng thái đã chọn sau khi refresh"
    )