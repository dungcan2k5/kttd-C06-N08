# WEEK 7: Đặc tả Kịch bản Kiểm thử (Test Cases) – Điều khiển động (Dynamic Controls)

- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/dynamic_controls`
- **Công cụ & Framework:** Python, Selenium WebDriver, Pytest
- **Cơ chế đồng bộ:** Explicit Wait (`WebDriverWait`, `expected_conditions` và lớp điều kiện chờ tự viết `__call__`)

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest tương ứng | Phân loại |
| :--- | :--- | :--- | :--- |
| **TC01** | Xóa và thêm lại Checkbox động | `test_dynamic_checkbox_remove_and_add` | Positive (DOM Manipulation) |
| **TC02** | Kích hoạt ô nhập liệu và nhập văn bản | `test_dynamic_input_enable_and_send_keys` | Positive (Functional) |
| **TC03** | Vô hiệu hóa lại ô nhập liệu bằng điều kiện chờ tự viết (`__call__`) | `test_dynamic_input_disable_with_custom_wait` | Positive (Custom Wait) |
| **TC04** | Cố tình nhập văn bản khi ô input đang bị khóa | `test_dynamic_input_send_keys_when_disabled_negative` | Negative (Error Handling) |
| **TC05** | Trạng thái điều khiển động không được lưu sau khi tải lại trang | `test_dynamic_controls_not_persisted_after_refresh` | Negative / Non-Persistence |

---

## Chi tiết từng kịch bản kiểm thử

### TC01: Xóa và thêm lại Checkbox động (Positive)

- **Hàm tự động hóa:** `test_dynamic_checkbox_remove_and_add`
- **URL:** `https://the-internet.herokuapp.com/dynamic_controls`
- **Mục tiêu:** Xác nhận thao tác bấm nút `Remove` xóa hoàn toàn checkbox khỏi cây DOM và bấm `Add` khôi phục lại checkbox sau khi tiến trình bất đồng bộ hoàn tất.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `EC.element_to_be_clickable`, `EC.invisibility_of_element_located`, `EC.text_to_be_present_in_element`, `is_enabled()`, `click()`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome khởi chạy thành công và mở trang `/dynamic_controls`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang `/dynamic_controls` và kiểm tra checkbox ban đầu | `checkbox.is_enabled()` | Checkbox hiển thị, `is_enabled()` trả về `True`, nút hiển thị nhãn `"Remove"`. |
| 2 | Bấm nút **Remove** và chờ hiệu ứng xử lý xong | `remove_btn.click()` | Thanh `#loading` biến mất, checkbox biến mất khỏi DOM (`invisibility_of_element_located`), hiển thị thông báo `"It's gone!"`. |
| 3 | Bấm nút **Add** và chờ hiệu ứng xử lý xong | `add_btn.click()` | Thanh `#loading` biến mất, checkbox xuất hiện lại và sẵn sàng tương tác (`element_to_be_clickable`), hiển thị thông báo `"It's back!"`. |

---

### TC02: Kích hoạt ô nhập liệu và nhập văn bản (Positive)

- **Hàm tự động hóa:** `test_dynamic_input_enable_and_send_keys`
- **URL:** `https://the-internet.herokuapp.com/dynamic_controls`
- **Mục tiêu:** Xác nhận ô nhập liệu mặc định bị vô hiệu hóa (`disabled`), sau khi bấm `Enable` sẽ cho phép người dùng nhập văn bản bình thường.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `is_enabled()`, `EC.element_to_be_clickable`, `EC.invisibility_of_element_located`, `EC.text_to_be_present_in_element`, `send_keys()`.
- **Điều kiện tiên quyết:** Trang `/dynamic_controls` ở trạng thái mặc định ban đầu.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Kiểm tra trạng thái mặc định của ô nhập liệu | `input_box.is_enabled()` | Trả về `False` (ô input bị khóa), nút hiển thị nhãn `"Enable"`. |
| 2 | Bấm nút **Enable** và chờ quá trình mở khóa | `enable_btn.click()` | Thanh `#loading` ẩn đi, `enabled_input.is_enabled()` chuyển thành `True`, hiển thị thông báo `"It's enabled!"`. |
| 3 | Nhập chuỗi ký tự vào ô nhập liệu | `send_keys("Selenium Dynamic Controls")` | Ô input nhận đúng giá trị `"Selenium Dynamic Controls"`. |

---

### TC03: Vô hiệu hóa lại ô nhập liệu bằng điều kiện chờ tự viết (Positive)

- **Hàm tự động hóa:** `test_dynamic_input_disable_with_custom_wait`
- **URL:** `https://the-internet.herokuapp.com/dynamic_controls`
- **Mục tiêu:** Kiểm tra cơ chế chờ tùy chỉnh (`__call__`) trong `WebDriverWait` để đợi ô input chuyển từ trạng thái bật sang tắt sau khi bấm `Disable`, đồng thời đảm bảo dữ liệu đã nhập vẫn được giữ nguyên.
- **Hàm / Kỹ thuật Selenium sử dụng:** Lớp điều kiện chờ tự viết `element_to_be_disabled` (`__call__`), `WebDriverWait`, `is_enabled()`, `EC.invisibility_of_element_located`, `EC.text_to_be_present_in_element`, `send_keys()`.
- **Điều kiện tiên quyết:** Ô input đã được bấm `Enable` và nhập sẵn chuỗi `"Du lieu da nhap"`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở khóa ô input và nhập văn bản mẫu | `send_keys("Du lieu da nhap")` | Ô input ở trạng thái `is_enabled() == True` và chứa giá trị `"Du lieu da nhap"`. |
| 2 | Bấm nút **Disable** và chờ bằng lớp `element_to_be_disabled` | `wait.until(element_to_be_disabled(input_locator))` | Điều kiện chờ tự viết (`__call__`) đợi thành công đến khi phần tử bị vô hiệu hóa. |
| 3 | Kiểm tra trạng thái khóa và dữ liệu bên trong ô input | `disabled_input.is_enabled()`, `get_attribute("value")` | `is_enabled()` trả về `False`, hiện thông báo `"It's disabled!"`, văn bản `"Du lieu da nhap"` vẫn giữ nguyên. |

---

### TC04: Cố tình nhập văn bản khi ô input đang bị khóa (Negative)

- **Hàm tự động hóa:** `test_dynamic_input_send_keys_when_disabled_negative`
- **URL:** `https://the-internet.herokuapp.com/dynamic_controls`
- **Mục tiêu:** Xác nhận khi người dùng chưa bấm `Enable`, Selenium sẽ chặn thao tác nhập liệu vào ô input đang bị khóa và ném ra ngoại lệ `ElementNotInteractableException`.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `is_enabled()`, `send_keys()`, `pytest.raises(ElementNotInteractableException)`.
- **Điều kiện tiên quyết:** Trang `/dynamic_controls` tải xong ở trạng thái mặc định (chưa bấm `Enable`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Tìm ô nhập liệu và xác nhận trạng thái khóa | `input_box.is_enabled()` | Trả về `False`. |
| 2 | Gọi trực tiếp `send_keys()` vào ô input bị khóa | `input_box.send_keys("Nhap khi dang khoa")` | Ném ngoại lệ `ElementNotInteractableException` và giá trị ô input vẫn rỗng (`""`). |

---

### TC05: Trạng thái điều khiển động không được lưu sau khi tải lại trang (Negative / Non-Persistence)

- **Hàm tự động hóa:** `test_dynamic_controls_not_persisted_after_refresh`
- **URL:** `https://the-internet.herokuapp.com/dynamic_controls`
- **Mục tiêu:** Xác nhận mọi thay đổi bất đồng bộ trên trang (xóa checkbox, mở khóa ô input) sẽ bị mất khi người dùng tải lại trang (`driver.refresh()`).
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `EC.element_to_be_clickable`, `EC.invisibility_of_element_located`, `is_enabled()`, `driver.refresh()`.
- **Điều kiện tiên quyết:** Trang `/dynamic_controls` ở trạng thái mặc định ban đầu.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Bấm **Remove** ở khu vực checkbox và **Enable** ở khu vực input | `remove_btn.click()`, `enable_btn.click()` | Checkbox biến mất khỏi DOM và ô input chuyển sang trạng thái `is_enabled() == True`. |
| 2 | Tải lại trang trình duyệt | `driver.refresh()` | Trình duyệt tải lại toàn bộ trang và khởi tạo lại DOM gốc. |
| 3 | Kiểm tra trạng thái cả 2 khu vực sau khi tải lại trang | `checkbox_after.is_enabled()`, `input_after.is_enabled()` | Checkbox xuất hiện trở lại (`True`), ô input quay về trạng thái bị khóa (`False`), thông báo `#message` biến mất. |