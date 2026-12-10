import os
import pytest
# import time  # Bỏ comment dòng này khi cần dùng time.sleep() để demo trực quan
from selenium import webdriver
from selenium.common.exceptions import ElementNotInteractableException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class element_to_be_disabled:
    """
    Điều kiện chờ tự viết (__call__) theo chuẩn Selenium 5.1 Explicit Waits:
    Chờ cho đến khi phần tử bị vô hiệu hóa (is_enabled() == False).
    """

    def __init__(self, locator):
        self.locator = locator

    def __call__(self, driver):
        element = driver.find_element(*self.locator)
        if not element.is_enabled():
            return element
        return False


@pytest.fixture
def driver():
    chrome_options = webdriver.ChromeOptions()

    # Tự động bật Headless Mode trên Linux/Codespaces/CI
    # khi môi trường không có màn hình GUI (không có DISPLAY).
    if os.name != "nt" and not os.getenv("DISPLAY"):
        chrome_options.add_argument("--headless=new")

    # Các tùy chọn hỗ trợ Chrome chạy ổn định trong môi trường CI/Linux.
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Thiết lập kích thước cửa sổ trình duyệt.
    chrome_options.add_argument("--window-size=1920,1080")

    # Bật Performance Log để theo dõi HTTP response.
    chrome_options.set_capability(
        "goog:loggingPrefs",
        {"performance": "ALL"}
    )

    browser = webdriver.Chrome(options=chrome_options)

    yield browser

    # input("\nNhấn Enter để đóng trình duyệt...")  # Bỏ comment nếu muốn giữ trình duyệt khi demo
    # Đóng trình duyệt sau khi mỗi test kết thúc.
    browser.quit()


def test_dynamic_checkbox_remove_and_add(driver):
    """TC01 (Positive): Xóa và thêm lại Checkbox động"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    checkbox_locator = (By.CSS_SELECTOR, "#checkbox-example input[type='checkbox']")
    btn_locator = (By.CSS_SELECTOR, "#checkbox-example button")
    loading_locator = (By.CSS_SELECTOR, "#checkbox-example #loading")
    message_locator = (By.ID, "message")

    # Bước 1: Kiểm tra checkbox tồn tại và cho phép tương tác ban đầu
    checkbox = wait.until(EC.element_to_be_clickable(checkbox_locator))
    assert checkbox.is_enabled() is True, "Lỗi: Checkbox ban đầu phải ở trạng thái kích hoạt"
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái ban đầu

    # Bước 2: Bấm nút Remove và chờ checkbox biến mất khỏi DOM
    remove_btn = wait.until(EC.element_to_be_clickable(btn_locator))
    assert remove_btn.text == "Remove", "Lỗi: Nhãn nút ban đầu phải là 'Remove'"
    remove_btn.click()

    assert wait.until(EC.invisibility_of_element_located(loading_locator)), "Lỗi: Thanh loading không biến mất"
    assert wait.until(EC.invisibility_of_element_located(checkbox_locator)), "Lỗi: Checkbox chưa bị xóa khỏi DOM"
    assert wait.until(EC.text_to_be_present_in_element(message_locator, "It's gone!")), (
        "Lỗi: Không hiển thị thông báo 'It's gone!'"
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái sau khi bấm Remove

    # Bước 3: Bấm nút Add và chờ checkbox xuất hiện trở lại
    add_btn = wait.until(EC.element_to_be_clickable(btn_locator))
    assert add_btn.text == "Add", "Lỗi: Nhãn nút sau khi xóa phải đổi thành 'Add'"
    add_btn.click()

    assert wait.until(EC.invisibility_of_element_located(loading_locator)), "Lỗi: Thanh loading không biến mất"
    checkbox_restored = wait.until(EC.element_to_be_clickable(checkbox_locator))
    assert checkbox_restored.is_enabled() is True, "Lỗi: Checkbox khôi phục chưa sẵn sàng tương tác"
    assert wait.until(EC.text_to_be_present_in_element(message_locator, "It's back!")), (
        "Lỗi: Không hiển thị thông báo 'It's back!'"
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái sau khi bấm Add

    print("\n[PASS] TC01: Kiểm tra xóa và thêm lại Checkbox động thành công!")


def test_dynamic_input_enable_and_send_keys(driver):
    """TC02 (Positive): Kích hoạt ô nhập liệu và nhập văn bản"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    input_locator = (By.CSS_SELECTOR, "#input-example input[type='text']")
    btn_locator = (By.CSS_SELECTOR, "#input-example button")
    loading_locator = (By.CSS_SELECTOR, "#input-example #loading")
    message_locator = (By.ID, "message")

    # Bước 1: Kiểm tra ô nhập liệu ban đầu bị vô hiệu hóa
    input_box = wait.until(EC.presence_of_element_located(input_locator))
    assert input_box.is_enabled() is False, "Lỗi: Ô nhập liệu mặc định phải ở trạng thái bị khóa (disabled)"
    # time.sleep(1.5)  # Bỏ comment để quan sát ô input đang bị khóa

    # Bước 2: Bấm nút Enable và chờ ô input sẵn sàng
    enable_btn = wait.until(EC.element_to_be_clickable(btn_locator))
    assert enable_btn.text == "Enable", "Lỗi: Nhãn nút ban đầu phải là 'Enable'"
    enable_btn.click()

    assert wait.until(EC.invisibility_of_element_located(loading_locator)), "Lỗi: Thanh loading không biến mất"
    enabled_input = wait.until(EC.element_to_be_clickable(input_locator))
    assert enabled_input.is_enabled() is True, "Lỗi: Ô nhập liệu chưa được mở khóa sau khi bấm Enable"
    assert wait.until(EC.text_to_be_present_in_element(message_locator, "It's enabled!")), (
        "Lỗi: Không hiển thị thông báo 'It's enabled!'"
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát ô input sau khi được mở khóa

    # Bước 3: Nhập dữ liệu vào ô input bằng send_keys
    sample_text = "Selenium Dynamic Controls"
    enabled_input.send_keys(sample_text)
    assert enabled_input.get_attribute("value") == sample_text, "Lỗi: Văn bản nhập vào ô input không khớp"
    # time.sleep(1.5)  # Bỏ comment để quan sát văn bản đã nhập

    print("\n[PASS] TC02: Kích hoạt ô nhập liệu và nhập văn bản thành công!")


def test_dynamic_input_disable_with_custom_wait(driver):
    """TC03 (Positive): Vô hiệu hóa lại ô nhập liệu bằng điều kiện chờ tự viết (__call__)"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    input_locator = (By.CSS_SELECTOR, "#input-example input[type='text']")
    btn_locator = (By.CSS_SELECTOR, "#input-example button")
    loading_locator = (By.CSS_SELECTOR, "#input-example #loading")
    message_locator = (By.ID, "message")

    # Bước 1: Mở khóa ô input và nhập sẵn dữ liệu
    wait.until(EC.element_to_be_clickable(btn_locator)).click()
    enabled_input = wait.until(EC.element_to_be_clickable(input_locator))
    sample_text = "Du lieu da nhap"
    enabled_input.send_keys(sample_text)
    assert enabled_input.is_enabled() is True, "Lỗi: Ô input phải đang mở khóa trước khi bấm Disable"
    # time.sleep(1.5)  # Bỏ comment để quan sát ô input đang mở và có dữ liệu

    # Bước 2: Bấm nút Disable và dùng lớp chờ tự viết (element_to_be_disabled)
    disable_btn = wait.until(EC.element_to_be_clickable(btn_locator))
    assert disable_btn.text == "Disable", "Lỗi: Nhãn nút phải là 'Disable'"
    disable_btn.click()

    assert wait.until(EC.invisibility_of_element_located(loading_locator)), "Lỗi: Thanh loading không biến mất"
    disabled_input = wait.until(element_to_be_disabled(input_locator))

    # Bước 3: Xác nhận ô input đã bị khóa lại và dữ liệu cũ vẫn được giữ nguyên
    assert disabled_input.is_enabled() is False, "Lỗi: Ô input chưa chuyển sang trạng thái bị vô hiệu hóa"
    assert wait.until(EC.text_to_be_present_in_element(message_locator, "It's disabled!")), (
        "Lỗi: Không hiển thị thông báo 'It's disabled!'"
    )
    assert disabled_input.get_attribute("value") == sample_text, "Lỗi: Dữ liệu đã nhập bị mất sau khi Disable"
    # time.sleep(1.5)  # Bỏ comment để quan sát ô input bị khóa lại cùng dữ liệu cũ

    print("\n[PASS] TC03: Vô hiệu hóa ô nhập liệu bằng điều kiện chờ tự viết thành công!")


def test_dynamic_input_send_keys_when_disabled_negative(driver):
    """TC04 (Negative): Cố tình nhập văn bản khi ô input đang bị khóa"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    input_locator = (By.CSS_SELECTOR, "#input-example input[type='text']")
    input_box = wait.until(EC.presence_of_element_located(input_locator))

    # Xác nhận ô input đang bị vô hiệu hóa
    assert input_box.is_enabled() is False, "Lỗi: Ô input mặc định phải bị vô hiệu hóa"
    # time.sleep(1.5)  # Bỏ comment để quan sát ô input bị khóa trước khi thử nhập

    # Cố tình gọi send_keys() lên phần tử bị disabled -> Kỳ vọng ném ElementNotInteractableException
    with pytest.raises(ElementNotInteractableException):
        input_box.send_keys("Nhap khi dang khoa")

    assert input_box.get_attribute("value") == "", "Lỗi: Ô input bị khóa không được phép nhận giá trị văn bản"
    # time.sleep(1.5)  # Bỏ comment để quan sát ô input vẫn trống

    print("\n[PASS] TC04: Hệ thống chặn thao tác nhập vào ô input bị khóa đúng kỳ vọng!")


def test_dynamic_controls_not_persisted_after_refresh(driver):
    """TC05 (Negative / Non-Persistence): Trạng thái điều khiển động không được lưu sau khi tải lại trang"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    checkbox_locator = (By.CSS_SELECTOR, "#checkbox-example input[type='checkbox']")
    checkbox_btn_locator = (By.CSS_SELECTOR, "#checkbox-example button")
    input_locator = (By.CSS_SELECTOR, "#input-example input[type='text']")
    input_btn_locator = (By.CSS_SELECTOR, "#input-example button")

    # Bước 1: Xóa checkbox và kích hoạt ô nhập liệu
    wait.until(EC.element_to_be_clickable(checkbox_btn_locator)).click()
    assert wait.until(EC.invisibility_of_element_located(checkbox_locator)), "Lỗi: Checkbox chưa bị xóa"

    wait.until(EC.element_to_be_clickable(input_btn_locator)).click()
    enabled_input = wait.until(EC.element_to_be_clickable(input_locator))
    assert enabled_input.is_enabled() is True, "Lỗi: Ô input chưa được mở khóa"
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái đã thay đổi trước khi refresh

    # Bước 2: Tải lại trang (Refresh)
    driver.refresh()

    # Bước 3: Xác nhận cả 2 khu vực đều quay về trạng thái mặc định ban đầu
    checkbox_after = wait.until(EC.element_to_be_clickable(checkbox_locator))
    input_after = wait.until(EC.presence_of_element_located(input_locator))

    assert checkbox_after.is_enabled() is True, "Lỗi: Checkbox không xuất hiện trở lại sau khi tải lại trang"
    assert input_after.is_enabled() is False, "Lỗi: Ô input không quay về trạng thái bị khóa sau khi tải lại trang"
    assert len(driver.find_elements(By.ID, "message")) == 0, "Lỗi: Thông báo trạng thái vẫn còn sau khi refresh"
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái mặc định sau khi refresh

    print("\n[PASS] TC05: Xác nhận trạng thái điều khiển động không lưu sau khi refresh thành công!")


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])