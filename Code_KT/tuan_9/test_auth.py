import os
import json
import pytest
# import time  # Bỏ comment dòng này khi cần dùng time.sleep() để demo trực quan
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://the-internet.herokuapp.com"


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


def get_http_status(driver, endpoint):
    """
    Lấy mã HTTP status từ Chrome Performance Log.
    Chỉ lấy response thuộc endpoint đang kiểm thử.
    """
    logs = driver.get_log("performance")
    statuses = []

    for entry in logs:
        message = json.loads(entry["message"])["message"]

        if message["method"] == "Network.responseReceived":
            response = message["params"]["response"]

            if endpoint in response["url"]:
                statuses.append(response["status"])

    return statuses


@pytest.mark.parametrize(
    "endpoint, expected_heading",
    [
        ("basic_auth", "Basic Auth"),
        ("digest_auth", "Digest Auth"),
    ]
)
def test_auth_valid(driver, endpoint, expected_heading):
    """
    TC01 & TC02 (Positive): Xác thực thành công với thông tin hợp lệ (admin:admin).
    Sử dụng đầy đủ: get(https://user:pass@...), title, page_source, current_url, find_element, text.
    """
    # Chèn username và password trực tiếp vào URL: https://admin:admin@domain/path
    url = f"{BASE_URL.replace('https://', 'https://admin:admin@')}/{endpoint}"

    # Xóa log cũ trước khi thực hiện request
    driver.get_log("performance")
    driver.get(url)

    # Chờ nội dung trang sau khi xác thực hiển thị
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".example p"))
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát trang sau khi đăng nhập thành công

    # Sử dụng find_element và .text để kiểm tra tiêu đề và nội dung xác nhận
    heading_el = driver.find_element(By.TAG_NAME, "h3")
    message_el = driver.find_element(By.CSS_SELECTOR, ".example p")

    assert heading_el.text.strip() == expected_heading, (
        f"{endpoint}: Tiêu đề h3 sai ('{heading_el.text}'), kỳ vọng '{expected_heading}'"
    )
    assert "Congratulations! You must have the proper credentials." in message_el.text, (
        f"{endpoint}: Nội dung thông báo thành công không khớp ('{message_el.text}')"
    )

    # Kiểm tra title, page_source và current_url
    assert driver.title == "The Internet", f"{endpoint}: Tiêu đề tab trình duyệt không đúng ('{driver.title}')"
    assert "Congratulations" in driver.page_source, f"{endpoint}: Không tìm thấy nội dung chúc mừng trong page_source"
    assert driver.current_url == f"{BASE_URL}/{endpoint}", (
        f"{endpoint}: URL hiện tại không khớp ('{driver.current_url}')"
    )

    # Kiểm tra HTTP status 200 từ Performance Log
    statuses = get_http_status(driver, f"/{endpoint}")
    assert 200 in statuses, f"{endpoint}: Không nhận được HTTP 200 (statuses={statuses})"

    print(f"\n[PASS] {endpoint}: Đăng nhập hợp lệ thành công!")


@pytest.mark.parametrize(
    "endpoint",
    ["basic_auth", "digest_auth"]
)
def test_auth_invalid(driver, endpoint):
    """
    TC03 & TC04 (Negative): Từ chối truy cập khi thông tin đăng nhập sai (wrong:wrong).
    """
    url = f"{BASE_URL.replace('https://', 'https://wrong:wrong@')}/{endpoint}"

    driver.get_log("performance")
    driver.get(url)
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái từ chối truy cập

    statuses = get_http_status(driver, f"/{endpoint}")
    assert 401 in statuses, f"{endpoint}: Mong đợi HTTP 401 khi sai thông tin đăng nhập (statuses={statuses})"

    assert "Congratulations" not in driver.page_source, (
        f"{endpoint}: Thông tin đăng nhập sai nhưng vẫn xuất hiện nội dung xác thực!"
    )
    assert driver.title != "The Internet", f"{endpoint}: Trang lỗi 401 không được hiển thị tiêu đề trang đã xác thực"
    assert f"/{endpoint}" in driver.current_url, f"{endpoint}: Đường dẫn hiện tại bị sai lệch ('{driver.current_url}')"

    print(f"\n[PASS] {endpoint}: Hệ thống chặn thông tin đăng nhập sai (HTTP 401) đúng kỳ vọng!")


@pytest.mark.parametrize(
    "endpoint",
    ["basic_auth", "digest_auth"]
)
def test_auth_no_credentials(driver, endpoint):
    """
    TC05 & TC06 (Negative): Truy cập trực tiếp URL không kèm thông tin xác thực.
    """
    url = f"{BASE_URL}/{endpoint}"

    driver.get_log("performance")
    driver.get(url)
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái chưa xác thực

    statuses = get_http_status(driver, f"/{endpoint}")
    assert 401 in statuses, f"{endpoint}: Mong đợi HTTP 401 khi không gửi thông tin đăng nhập (statuses={statuses})"

    assert "Congratulations" not in driver.page_source, (
        f"{endpoint}: Không nhập tài khoản nhưng vẫn truy cập được nội dung bảo mật!"
    )
    assert driver.current_url == url, f"{endpoint}: current_url không khớp ('{driver.current_url}')"

    print(f"\n[PASS] {endpoint}: Hệ thống từ chối truy cập không có thông tin xác thực (HTTP 401)!")


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])