# WEEK 6: Đặc tả Kịch bản Kiểm thử (Test Cases) – Danh sách chọn & Ô đánh dấu

- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/dropdown`, `/checkboxes`
- **Công cụ & Framework:** Python, Selenium WebDriver, Pytest
- **Cơ chế đồng bộ:** Explicit Wait (`WebDriverWait` + `expected_conditions`)

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest tương ứng | Trang kiểm thử | Phân loại |
| :--- | :--- | :--- | :--- | :--- |
| **TC01** | Kiểm tra trạng thái mặc định của Dropdown | `test_dropdown_default_state` | `/dropdown` | Positive (UI / State) |
| **TC02** | Kiểm tra thao tác chọn giá trị trong Dropdown bằng nhiều phương thức | `test_dropdown_selection_methods` | `/dropdown` | Positive (Functional) |
| **TC03** | Kiểm tra trạng thái mặc định và thao tác bật/tắt Checkboxes | `test_checkboxes_toggle` | `/checkboxes` | Positive (Happy Path) |
| **TC04** | Trạng thái checkbox không được lưu sau khi tải lại trang | `test_checkboxes_not_persisted_after_refresh` | `/checkboxes` | Negative / Non-Persistence |

---

## Chi tiết từng kịch bản kiểm thử

### TC01: Kiểm tra trạng thái mặc định của Dropdown

- **Hàm tự động hóa:** `test_dropdown_default_state`
- **URL:** `https://the-internet.herokuapp.com/dropdown`
- **Mục tiêu:** Xác nhận danh sách chọn `<select>` hiển thị đầy đủ số lượng tùy chọn, văn bản mặc định chính xác và tùy chọn mặc định bị vô hiệu hóa (`disabled`).
- **Locator & Hàm Selenium sử dụng:** `By.ID` (`"dropdown"`), `Select`, `options`, `first_selected_option`, `is_enabled()`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome khởi chạy thành công và kết nối được tới trang `/dropdown`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang Dropdown | `driver.get(".../dropdown")` | Trang tải thành công, phần tử `#dropdown` xuất hiện trên DOM. |
| 2 | Khởi tạo đối tượng `Select` và đếm tổng số lựa chọn | `len(select_obj.options)` | Danh sách có đúng **3** phần tử `<option>`. |
| 3 | Lấy tùy chọn đang được chọn mặc định | `select_obj.first_selected_option.text` | Văn bản hiển thị là `"Please select an option"`. |
| 4 | Kiểm tra khả năng tương tác của tùy chọn mặc định | `default_option.is_enabled()` | Trả về `False` (tùy chọn mặc định bị vô hiệu hóa, không thể chọn lại). |

---

### TC02: Kiểm tra thao tác chọn giá trị trong Dropdown bằng nhiều phương thức

- **Hàm tự động hóa:** `test_dropdown_selection_methods`
- **URL:** `https://the-internet.herokuapp.com/dropdown`
- **Mục tiêu:** Xác nhận người dùng có thể chọn lần lượt các tùy chọn trong Dropdown thông qua thuộc tính `value`, văn bản hiển thị (`visible_text`) và chỉ số (`index`).
- **Locator & Hàm Selenium sử dụng:** `By.ID` (`"dropdown"`), `Select`, `select_by_value()`, `select_by_visible_text()`, `select_by_index()`, `first_selected_option`.
- **Điều kiện tiên quyết:** Phần tử `#dropdown` sẵn sàng để tương tác (`element_to_be_clickable`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang Dropdown và chờ phần tử sẵn sàng | `driver.get(".../dropdown")` | Phần tử `#dropdown` hiển thị và cho phép click. |
| 2 | Chọn tùy chọn theo thuộc tính HTML `value` | `select_by_value("1")` | Tùy chọn đang chọn (`first_selected_option.text`) cập nhật thành `"Option 1"`. |
| 3 | Chọn tùy chọn theo văn bản hiển thị | `select_by_visible_text("Option 2")` | Tùy chọn đang chọn cập nhật thành `"Option 2"`. |
| 4 | Chọn lại tùy chọn theo chỉ số `index` (bắt đầu từ 0) | `select_by_index(1)` | Tùy chọn đang chọn cập nhật về `"Option 1"`. |

---

### TC03: Kiểm tra trạng thái mặc định và thao tác bật/tắt Checkboxes (Happy Path)

- **Hàm tự động hóa:** `test_checkboxes_toggle`
- **URL:** `https://the-internet.herokuapp.com/checkboxes`
- **Mục tiêu:** Xác nhận thuộc tính HTML, trạng thái mặc định ban đầu và khả năng chuyển đổi trạng thái (tick / bỏ tick) của các ô đánh dấu trên trang.
- **Locator & Hàm Selenium sử dụng:** `By.CSS_SELECTOR` (`"form#checkboxes input"`), `find_elements()`, `get_attribute("type")`, `is_enabled()`, `is_selected()`, `click()`.
- **Điều kiện tiên quyết:** Trang `/checkboxes` tải hoàn tất và hiển thị đầy đủ các phần tử `<input>` bên trong `form#checkboxes`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang Checkboxes và tìm tất cả phần tử `input` | `find_elements(By.CSS_SELECTOR, "form#checkboxes input")` | Tìm thấy đúng **2** phần tử (`cb1`, `cb2`). |
| 2 | Kiểm tra thuộc tính loại thẻ và trạng thái kích hoạt | `get_attribute("type")`, `is_enabled()` | Cả 2 phần tử đều có `type == "checkbox"` và `is_enabled() is True`. |
| 3 | Kiểm tra trạng thái tick mặc định trước khi thao tác | `cb1.is_selected()`, `cb2.is_selected()` | `cb1` chưa được chọn (`False`), `cb2` đã được chọn sẵn (`True`). |
| 4 | Click vào Checkbox 1 (`cb1`) | `cb1.click()` | `cb1.is_selected()` chuyển sang `True` (đã tick). |
| 5 | Click vào Checkbox 2 (`cb2`) | `cb2.click()` | `cb2.is_selected()` chuyển sang `False` (đã bỏ tick). |

---

### TC04: Trạng thái checkbox không được lưu sau khi tải lại trang (Negative / Non-Persistence Case)

- **Hàm tự động hóa:** `test_checkboxes_not_persisted_after_refresh`
- **URL:** `https://the-internet.herokuapp.com/checkboxes`
- **Mục tiêu:** Kiểm tra rằng trạng thái checkbox đã thay đổi bởi người dùng sẽ bị mất sau khi tải lại trang, xác nhận trang không có cơ chế lưu trạng thái bền vững (no persistence).
- **Locator & Hàm Selenium sử dụng:** `By.CSS_SELECTOR` (`"form#checkboxes input"`), `find_elements()`, `is_selected()`, `click()`, `driver.refresh()`.
- **Điều kiện tiên quyết:** Trang `/checkboxes` ở trạng thái mặc định ban đầu (`cb1 = False`, `cb2 = True`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang Checkboxes và kiểm tra trạng thái gốc | `cb1.is_selected()`, `cb2.is_selected()` | `cb1` ở trạng thái `False`, `cb2` ở trạng thái `True`. |
| 2 | Đảo ngược trạng thái cả 2 checkbox | `cb1.click()`, `cb2.click()` | `cb1` chuyển thành `True`, `cb2` chuyển thành `False`. |
| 3 | Tải lại trang web | `driver.refresh()` | Trình duyệt tải lại toàn bộ trang và dựng lại cây DOM mới. |
| 4 | Tìm lại 2 phần tử checkbox trên DOM mới và kiểm tra trạng thái | `cb1_after.is_selected()`, `cb2_after.is_selected()` | Trạng thái vừa thao tác bị mất; cả 2 quay về mặc định (`cb1_after == False`, `cb2_after == True`). |