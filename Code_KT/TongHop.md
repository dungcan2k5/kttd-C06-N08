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



# WEEK 8: Đặc tả Kịch bản Kiểm thử (Test Cases) – Đẩy & Tải File (Upload & Download)

- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/upload`, `/download`
- **Tệp mã nguồn kiểm thử:** `test_upload.py` (TC01–TC03), `test_download.py` (TC04–TC06)
- **Công cụ & Framework:** Python, Selenium WebDriver, Pytest
- **Hàm / Kỹ thuật đặc tả áp dụng:** `send_keys`, `os.path.abspath`, `ChromeOptions`, `add_experimental_option`, `WebDriverWait`, `os.path.exists`

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest & Tệp nguồn | Phân loại | Kết quả Pytest kỳ vọng |
| :--- | :--- | :--- | :--- | :---: |
| **TC01** | Tải lên tệp văn bản hợp lệ (`.txt`) | `test_upload_valid_file` (`test_upload.py`) | Positive (Happy Path) | **PASSED** |
| **TC02** | Bấm Upload khi chưa chọn tệp nào | `test_upload_empty_file_fail_case` (`test_upload.py`) | Negative / Fail Case | **FAILED** |
| **TC03** | Tải lên tệp định dạng thực thi không hợp lệ (`.exe`) | `test_upload_invalid_file_fail_case` (`test_upload.py`) | Negative / Fail Case | **FAILED** |
| **TC04** | Tải xuống tệp đầu tiên trong danh sách | `test_download_first_file` (`test_download.py`) | Positive (Happy Path) | **PASSED** |
| **TC05** | Tải xuống tệp thứ hai khác trong danh sách | `test_download_second_file` (`test_download.py`) | Positive (Functional) | **PASSED** |
| **TC06** | Truy cập URL tải tệp không tồn tại trên máy chủ | `test_download_non_existent_file_negative` (`test_download.py`) | Negative (Error Handling) | **PASSED** |

---

## Phần A: Chức năng Đẩy tệp lên (`test_upload.py` – `/upload`)

### TC01: Tải lên tệp văn bản hợp lệ (Positive)

- **Hàm tự động hóa:** `test_upload_valid_file`
- **URL:** `https://the-internet.herokuapp.com/upload`
- **Mục tiêu:** Xác nhận người dùng có thể chọn một tệp `.txt` hợp lệ, tải lên máy chủ và nhận thông báo thành công cùng đúng tên tệp đã gửi.
- **Hàm Selenium / Python sử dụng:** `os.path.abspath`, `os.path.exists`, `WebDriverWait`, `EC.presence_of_element_located`, `send_keys`, `EC.visibility_of_element_located`.
- **Điều kiện tiên quyết:** Tệp tạm `kiem_thu_nhom08.txt` được tạo sẵn và tồn tại trên hệ thống (`os.path.exists(file_path) == True`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang `/upload` và truyền đường dẫn tệp vào ô chọn tệp | `file_input.send_keys(file_path)` | Ô `#file-upload` nhận đúng đường dẫn tuyệt đối của tệp `kiem_thu_nhom08.txt`. |
| 2 | Bấm nút **Upload** để gửi biểu mẫu lên máy chủ | `upload_button.click()` | Trình duyệt gửi yêu cầu tải tệp lên và chuyển sang trang kết quả. |
| 3 | Kiểm tra tiêu đề và tên tệp hiển thị trên trang kết quả | `h3`, `#uploaded-files` | Tiêu đề hiển thị `"File Uploaded!"` và `#uploaded-files` hiển thị chính xác `"kiem_thu_nhom08.txt"` (**PASSED**). |

---

### TC02: Bấm Upload khi chưa chọn tệp nào (Fail Case)

- **Hàm tự động hóa:** `test_upload_empty_file_fail_case`
- **URL:** `https://the-internet.herokuapp.com/upload`
- **Mục tiêu:** Kiểm tra khả năng ràng buộc dữ liệu đầu vào khi người dùng bỏ trống ô chọn tệp và bấm nút `Upload`.
- **Hàm Selenium / Python sử dụng:** `WebDriverWait`, `EC.element_to_be_clickable`, `click()`.
- **Điều kiện tiên quyết:** Trang `/upload` tải xong ở trạng thái mặc định (chưa chọn tệp).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở trang `/upload` và để trống ô `#file-upload` | Không gọi `send_keys` | Ô chọn tệp ở trạng thái rỗng (`No file chosen`). |
| 2 | Bấm trực tiếp vào nút **Upload** | `upload_button.click()` | Hệ thống phải chặn gửi biểu mẫu và hiển thị thông báo `"No file was chosen"`. *(Thực tế: máy chủ lỗi 500 `"Internal Server Error"` $\rightarrow$ Pytest báo **FAILED**)*. |

---

### TC03: Tải lên tệp định dạng thực thi không hợp lệ `.exe` (Fail Case)

- **Hàm tự động hóa:** `test_upload_invalid_file_fail_case`
- **URL:** `https://the-internet.herokuapp.com/upload`
- **Mục tiêu:** Kiểm tra hệ thống có từ chối tệp thực thi nguy hiểm (`.exe`) khi người dùng cố tình tải lên hay không.
- **Hàm Selenium / Python sử dụng:** `os.path.abspath`, `os.path.exists`, `WebDriverWait`, `send_keys`, `EC.visibility_of_element_located`.
- **Điều kiện tiên quyết:** Tệp thử nghiệm `virus_gia.exe` được tạo trong thư mục tạm `tmp_path`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Truyền đường dẫn tuyệt đối của tệp `virus_gia.exe` vào `#file-upload` | `file_input.send_keys(file_path)` | Ô chọn tệp nhận đường dẫn tệp `virus_gia.exe`. |
| 2 | Bấm nút **Upload** và kiểm tra thông báo phản hồi | `upload_button.click()`, kiểm tra thẻ `h3` | Hệ thống phải từ chối tệp `.exe` và báo `"Unsupported file format"`. *(Thực tế: trang mẫu chấp nhận mọi loại tệp và hiện `"File Uploaded!"` $\rightarrow$ Pytest báo **FAILED**)*. |

---

## Phần B: Chức năng Tải tệp xuống (`test_download.py` – `/download`)

### TC04: Tải xuống tệp đầu tiên trong danh sách (Positive)

- **Hàm tự động hóa:** `test_download_first_file`
- **URL:** `https://the-internet.herokuapp.com/download`
- **Mục tiêu:** Xác nhận trình duyệt tự động tải tệp về thư mục cấu hình mà không hiện hộp thoại lưu file và tệp tải về có dữ liệu hợp lệ.
- **Hàm Selenium / Python sử dụng:** `ChromeOptions`, `add_experimental_option`, `WebDriverWait`, `os.path.abspath`, `os.path.exists`.
- **Điều kiện tiên quyết:** `ChromeOptions` đã cấu hình `download.default_directory` trỏ về thư mục tạm và `download.prompt_for_download = False`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới `/download` và lấy danh sách liên kết tệp | `#content .example a` | Hiển thị danh sách liên kết tệp; chọn tệp đầu tiên (ưu tiên `.txt`). |
| 2 | Click vào liên kết tệp để bắt đầu tải xuống | `target_link.click()` | Trình duyệt tự động tải tệp mà không mở cửa sổ chọn thư mục. |
| 3 | Chờ quá trình tải hoàn tất và kiểm tra tệp trên ổ đĩa | `os.path.exists(expected_path)` | Tệp xuất hiện tại `download_dir`, không còn đuôi `.crdownload` và dung lượng `> 0` bytes (**PASSED**). |

---

### TC05: Tải xuống tệp thứ hai khác trong danh sách (Positive)

- **Hàm tự động hóa:** `test_download_second_file`
- **URL:** `https://the-internet.herokuapp.com/download`
- **Mục tiêu:** Xác nhận khả năng tải xuống một tệp khác (khác với tệp ở TC04) và lưu đúng tên tệp gốc trên hệ thống tệp cục bộ.
- **Hàm Selenium / Python sử dụng:** `ChromeOptions`, `add_experimental_option`, `WebDriverWait`, `os.path.abspath`, `os.path.exists`.
- **Điều kiện tiên quyết:** Trang `/download` có tối thiểu 2 liên kết tệp tải xuống.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở trang `/download` và chọn liên kết tệp thứ hai | `links` (ưu tiên định dạng khác `.txt` nếu có) | Lấy được tên tệp thứ hai và đường dẫn đích tuyệt đối `expected_path`. |
| 2 | Click liên kết tệp thứ hai và chờ tệp ghi xong xuống đĩa | `target_link.click()`, `os.path.exists(expected_path)` | Tệp tồn tại trong thư mục tải xuống, dung lượng `> 0` bytes và tên tệp khớp với liên kết trên web (**PASSED**). |

---

### TC06: Truy cập URL tải tệp không tồn tại trên máy chủ (Negative)

- **Hàm tự động hóa:** `test_download_non_existent_file_negative`
- **URL:** `https://the-internet.herokuapp.com/download/tep_khong_ton_tai_99999.txt`
- **Mục tiêu:** Xác nhận khi người dùng truy cập một đường dẫn tải tệp không tồn tại, máy chủ trả về thông báo lỗi và trình duyệt không lưu tệp rỗng/lỗi về thư mục cục bộ.
- **Hàm Selenium / Python sử dụng:** `WebDriverWait`, `os.path.abspath`, `os.path.exists`.
- **Điều kiện tiên quyết:** Tên tệp `tep_khong_ton_tai_99999.txt` không tồn tại trên máy chủ.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng trực tiếp tới URL của tệp không tồn tại | `driver.get(".../download/tep_khong_ton_tai_99999.txt")` | Máy chủ phản hồi trang lỗi (`"Not Found"` hoặc `"Internal Server Error"`). |
| 2 | Kiểm tra thư mục tải xuống cục bộ | `os.path.exists(expected_path)` | Trả về `False` — không có tệp nào được lưu về máy (**PASSED**). |



# WEEK 9: Đặc tả Kịch bản Kiểm thử (Test Cases) – Xác thực Basic & Digest

- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/basic_auth`, `/digest_auth`
- **Tệp mã nguồn kiểm thử:** `test_auth.py`
- **Công cụ & Framework:** Python, Selenium WebDriver, Pytest, Chrome Performance Logging
- **Hàm / Thuộc tính đặc tả áp dụng:** `get (URL dạng https://user:pass@...)`, `title`, `page_source`, `current_url`, `find_element`, `text`

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest & Tham số | Phân loại | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- | :---: |
| **TC01** | Xác thực Basic Auth với tài khoản hợp lệ (`admin:admin`) | `test_auth_valid[basic_auth]` | Positive | **PASSED** |
| **TC02** | Xác thực Digest Auth với tài khoản hợp lệ (`admin:admin`) | `test_auth_valid[digest_auth]` | Positive | **PASSED** |
| **TC03** | Xác thực Basic Auth với tài khoản không hợp lệ (`wrong:wrong`) | `test_auth_invalid[basic_auth]` | Negative | **PASSED** |
| **TC04** | Xác thực Digest Auth với tài khoản không hợp lệ (`wrong:wrong`) | `test_auth_invalid[digest_auth]` | Negative | **PASSED** |
| **TC05** | Truy cập `/basic_auth` không kèm thông tin đăng nhập | `test_auth_no_credentials[basic_auth]` | Negative | **PASSED** |
| **TC06** | Truy cập `/digest_auth` không kèm thông tin đăng nhập | `test_auth_no_credentials[digest_auth]` | Negative | **PASSED** |

---

## Chi tiết từng nhóm kịch bản kiểm thử

### TC01 & TC02: Xác thực thành công với thông tin hợp lệ (`admin:admin`)

- **Hàm tự động hóa:** `test_auth_valid[basic_auth]` (TC01), `test_auth_valid[digest_auth]` (TC02)
- **URL:** `https://admin:admin@the-internet.herokuapp.com/basic_auth` và `/digest_auth`
- **Mục tiêu:** Xác nhận trình duyệt gửi thông tin xác thực qua URL thành công, máy chủ trả về mã HTTP `200` và hiển thị đầy đủ nội dung trang được bảo vệ.
- **Hàm / Thuộc tính sử dụng:** `driver.get()`, `find_element()`, `.text`, `driver.title`, `driver.page_source`, `driver.current_url`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome bật `goog:loggingPrefs` (`performance: ALL`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới URL có chèn sẵn tài khoản hợp lệ | `driver.get("https://admin:admin@.../basic_auth")` | Trình duyệt tự động xác thực và tải trang thành công. |
| 2 | Định vị thẻ tiêu đề `h3` và đoạn văn bản `.example p` | `find_element()`, `.text` | `h3.text` là `"Basic Auth"` (hoặc `"Digest Auth"`), `p.text` chứa `"Congratulations! You must have the proper credentials."`. |
| 3 | Kiểm tra thông tin trang và mã trạng thái HTTP | `title`, `page_source`, `current_url`, Performance Log | `title == "The Internet"`, `current_url` khớp endpoint (đã ẩn `admin:admin@`), nhận mã HTTP `200`. |

---

### TC03 & TC04: Từ chối truy cập khi thông tin đăng nhập sai (`wrong:wrong`)

- **Hàm tự động hóa:** `test_auth_invalid[basic_auth]` (TC03), `test_auth_invalid[digest_auth]` (TC04)
- **URL:** `https://wrong:wrong@the-internet.herokuapp.com/basic_auth` và `/digest_auth`
- **Mục tiêu:** Xác nhận khi người dùng cung cấp sai tên đăng nhập hoặc mật khẩu, máy chủ từ chối xác thực với mã lỗi HTTP `401 Unauthorized` và không hiển thị nội dung bảo mật.
- **Hàm / Thuộc tính sử dụng:** `driver.get()`, `driver.page_source`, `driver.title`, `driver.current_url`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome bật `goog:loggingPrefs` (`performance: ALL`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới URL kèm tài khoản không hợp lệ | `driver.get("https://wrong:wrong@.../basic_auth")` | Máy chủ từ chối thông tin xác thực sai. |
| 2 | Kiểm tra mã HTTP response và nội dung trang | Performance Log, `page_source`, `title`, `current_url` | Nhận mã HTTP `401`, `"Congratulations"` không có trong `page_source`, `title != "The Internet"`. |

---

### TC05 & TC06: Từ chối truy cập khi không cung cấp thông tin đăng nhập

- **Hàm tự động hóa:** `test_auth_no_credentials[basic_auth]` (TC05), `test_auth_no_credentials[digest_auth]` (TC06)
- **URL:** `https://the-internet.herokuapp.com/basic_auth` và `/digest_auth`
- **Mục tiêu:** Xác nhận hệ thống không cho phép truy cập ẩn danh vào các endpoint yêu cầu xác thực Basic/Digest.
- **Hàm / Thuộc tính sử dụng:** `driver.get()`, `driver.page_source`, `driver.current_url`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome ở phiên làm việc mới (chưa lưu cache thông tin đăng nhập).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Truy cập trực tiếp URL không chứa `user:pass@` | `driver.get("https://.../basic_auth")` | Máy chủ yêu cầu xác thực và phản hồi mã lỗi `401`. |
| 2 | Kiểm tra mã HTTP response và nội dung mã nguồn trang | Performance Log, `page_source`, `current_url` | Nhận mã HTTP `401`, `"Congratulations"` không xuất hiện trong `page_source`. |


# WEEK 10:  Đặc tả Kịch bản Kiểm thử (Test Cases) – Shadow DOM (`/shadowdom`)

- **Tuần / Nhóm thực hiện:** Tuần 10 – Team W2 (`kttd-C06-N08`)
- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/shadowdom`
- **Tệp mã nguồn kiểm thử:** `test_shadowdom.py`
- **Công cụ & Framework:** Python, Selenium WebDriver (Selenium 4 ShadowRoot API), Pytest
- **Cơ chế đồng bộ:** Explicit Wait (`WebDriverWait` + `expected_conditions`, tuyệt đối không dùng `time.sleep()`)
- **Hàm / Kỹ thuật đặc tả áp dụng:** `shadow_root`, `find_element(By.CSS_SELECTOR)`, `find_elements`, `text`, `execute_script`

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest tương ứng | Phụ trách (Issue) | Phân loại | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC01-1** | Smoke Test: Truy cập `.shadow_root` và kiểm tra văn bản chính | `test_shadow_dom_smoke_primary_text` | Phùng Dũng (`dungcan2k5`) – Issue 1 | Positive (Smoke) | **PASSED** |
| **TC01-2** | Smoke Test: Kiểm tra cấu trúc Shadow Host `my-paragraph` và thẻ `<slot>` | `test_shadow_dom_host_and_slot_structure` | Phùng Dũng (`dungcan2k5`) – Issue 1 | Positive (Smoke / UI) | **PASSED** |
| **TC02-1** | Kiểm tra đa phần tử Shadow Host và nội dung chiếu (projected) qua `<slot>` | `test_shadow_dom_multiple_elements_and_slots` | Ngô Quyết Thắng (`nqthang05`) – Issue 2 | Positive (Functional) | **PASSED** |
| **TC02-2** | Truy xuất và kiểm tra các phần tử danh sách lồng nhau (`<li>`) trong `<slot>` | `test_shadow_dom_nested_list_items` | Ngô Quyết Thắng (`nqthang05`) – Issue 2 | Positive (Functional) | **PASSED** |
| **TC03** | Đối chiếu chéo dữ liệu Shadow DOM giữa JavaScript `execute_script()` và `.shadow_root` | `test_shadow_dom_js_execute_script_parity` | Nguyễn Phúc Hưng (`ismehwngg`) – Issue 3 | Positive (Cross-Check) | **PASSED** |
| **TC04-1** | Kiểm tra tính đóng gói DOM: Tìm phần tử trong Shadow DOM từ Light DOM | `test_shadow_dom_outer_dom_isolation_negative` | Lê Thị Nga (`Nga Thi Le`) – Issue 4 | Negative (Isolation) | **PASSED** |
| **TC04-2** | Xử lý selector không tồn tại và sai cú pháp CSS bên trong `shadow_root` | `test_shadow_dom_invalid_selector_negative` | Lê Thị Nga (`Nga Thi Le`) – Issue 4 | Negative (Error Handling) | **PASSED** |

---

## Chi tiết từng kịch bản kiểm thử

### Issue 1 – Smoke Test & Cấu trúc Shadow Root cơ bản (Phùng Dũng – `dungcan2k5`)

#### TC01-1: Truy cập `.shadow_root` và kiểm tra văn bản chính (Positive)

- **Hàm tự động hóa:** `test_shadow_dom_smoke_primary_text`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Xác nhận Selenium 4 có thể định vị phần tử chủ (Shadow Host) `my-paragraph`, mở quyền truy cập vào `.shadow_root` và đọc đúng văn bản hiển thị bên trong thẻ `<p>`.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `EC.presence_of_element_located`, `By.CSS_SELECTOR`, `.shadow_root`, `find_element()`, `.text`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome khởi chạy thành công và kết nối được tới `/shadowdom`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang `/shadowdom` và chờ Shadow Host đầu tiên xuất hiện | `By.CSS_SELECTOR, "my-paragraph"` | Phần tử `<my-paragraph>` đầu tiên xuất hiện trên cây DOM. |
| 2 | Truy cập thuộc tính `.shadow_root` của phần tử chủ | `shadow_host.shadow_root` | Trả về đối tượng `ShadowRoot` hợp lệ (khác `None`). |
| 3 | Tìm thẻ `<p>` bên trong `shadow_root` và đọc nội dung văn bản | `shadow_root.find_element(By.CSS_SELECTOR, "p").text` | Văn bản hiển thị khớp chính xác `"Let's have some different text!"`. |

---

#### TC01-2: Kiểm tra cấu trúc Shadow Host `my-paragraph` và thẻ `<slot>` (Positive)

- **Hàm tự động hóa:** `test_shadow_dom_host_and_slot_structure`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Xác nhận tiêu đề trang, tổng số lượng phần tử chủ `my-paragraph` trên trang và cấu trúc thẻ `<slot name='my-text'>` bên trong Shadow Root đầu tiên.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `EC.visibility_of_element_located`, `EC.presence_of_all_elements_located`, `By.CSS_SELECTOR`, `.shadow_root`, `find_element()`, `get_attribute()`, `.text`.
- **Điều kiện tiên quyết:** Trang `/shadowdom` tải hoàn tất toàn bộ phần tử DOM và Shadow DOM.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở trang `/shadowdom` và kiểm tra tiêu đề chính `<h1>` | `By.CSS_SELECTOR, "h1"` | Tiêu đề hiển thị là `"Simple template"`. |
| 2 | Đếm toàn bộ các phần tử chủ `my-paragraph` trên trang | `EC.presence_of_all_elements_located((By.CSS_SELECTOR, "my-paragraph"))` | Tìm thấy đúng **2** phần tử `<my-paragraph>`. |
| 3 | Truy cập `shadow_hosts[0].shadow_root` và định vị thẻ `<slot>` | `slot[name='my-text']` | Thuộc tính `name` bằng `"my-text"`, văn bản hiển thị là `"Let's have some different text!"` (và `textContent` gốc là `"My default text"`). |

---

### Issue 2 – Kiểm thử đa phần tử & Slot Projection (Ngô Quyết Thắng – `nqthang05`)

#### TC02-1: Kiểm tra đa phần tử Shadow Host và nội dung chiếu qua `<slot>` (Positive)

- **Hàm tự động hóa:** `test_shadow_dom_multiple_elements_and_slots`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Xác nhận cả 2 Shadow Host `my-paragraph` đều chứa thẻ `<slot name='my-text'>` và kiểm tra chính xác loại thẻ HTML từ Light DOM được chiếu (projected) vào từng `<slot>` thông qua API `assignedElements({flatten: true})`.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `By.CSS_SELECTOR`, `.shadow_root`, `find_elements()`, `get_attribute()`, `execute_script()`, `.text`.
- **Điều kiện tiên quyết:** Cả 2 phần tử `my-paragraph` và `shadow_root` tương ứng đã sẵn sàng trên DOM.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Chờ đủ 2 phần tử chủ `my-paragraph` xuất hiện trên trang | `_wait_for_shadow_hosts(driver, expected_count=2)` | Trả về danh sách gồm đúng **2** Shadow Host. |
| 2 | Lấy danh sách thẻ `<slot>` trong Shadow Host 1 và truy xuất node được chiếu | `shadow_root.find_elements(By.CSS_SELECTOR, "slot")`, `assignedElements({flatten: true})` | Có 1 thẻ `<slot name='my-text'>`; node được chiếu là **1 thẻ `<span>`** có nội dung `"Let's have some different text!"`. |
| 3 | Lấy danh sách thẻ `<slot>` trong Shadow Host 2 và truy xuất node được chiếu | `shadow_root.find_elements(By.CSS_SELECTOR, "slot")`, `assignedElements({flatten: true})` | Có 1 thẻ `<slot name='my-text'>`; node được chiếu là **1 thẻ danh sách `<ul>`**. |

---

#### TC02-2: Truy xuất và kiểm tra các phần tử danh sách lồng nhau (`<li>`) trong `<slot>` (Positive)

- **Hàm tự động hóa:** `test_shadow_dom_nested_list_items`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Kiểm tra khả năng tìm kiếm các phần tử con lồng nhau (`<li>`) bên trong khối danh sách `<ul>` được chiếu qua `<slot>` của Shadow Host thứ 2.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `.shadow_root`, `find_elements(By.CSS_SELECTOR, "li")`, `execute_script()`, `.text`.
- **Điều kiện tiên quyết:** Shadow Host thứ 2 và thẻ `<slot>` bên trong đã tải xong.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Truy xuất các node được chiếu vào `<slot>` của `shadow_hosts[1]` | `_get_projected_elements(driver, slots[0])` | Lấy được phần tử danh sách `<ul>` được chiếu vào slot. |
| 2 | Tìm tất cả phần tử `<li>` bên trong node danh sách bằng `find_elements` | `node.find_elements(By.CSS_SELECTOR, "li")` | Tìm thấy đúng **2** phần tử `<li>`. |
| 3 | Kiểm tra thứ tự và nội dung văn bản của từng phần tử `<li>` | `[item.text.strip() for item in list_items]` | Danh sách văn bản khớp chính xác: `["Let's have some different text!", "In a list!"]`. |

---

### Issue 3 – Duyệt Shadow DOM bằng JavaScript `execute_script()` (Nguyễn Phúc Hưng – `ismehwngg`)

#### TC03: Đối chiếu chéo dữ liệu Shadow DOM giữa JS `execute_script()` và `.shadow_root` (Positive)

- **Hàm tự động hóa:** `test_shadow_dom_js_execute_script_parity`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Xác nhận kết quả truy vấn các phần tử bên trong `shadowRoot` bằng mã JavaScript (`arguments[0].shadowRoot.querySelector(...)`) đồng nhất 100% với API `.shadow_root` thuần của Selenium 4 trên tất cả các Shadow Host.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `EC.presence_of_all_elements_located`, `By.CSS_SELECTOR`, `driver.execute_script()`, `.shadow_root`, `find_element()`, `.text`.
- **Điều kiện tiên quyết:** Trang `/shadowdom` tải đầy đủ 2 Shadow Host `my-paragraph`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở trang `/shadowdom` và chờ tất cả Shadow Host `my-paragraph` xuất hiện | `EC.presence_of_all_elements_located((By.CSS_SELECTOR, "my-paragraph"))` | Tìm thấy đủ **2** Shadow Host để duyệt kiểm tra. |
| 2 | Truy vấn thẻ `<p>` trên từng host bằng cả `execute_script()` và `.shadow_root` | `querySelector('p')` vs `h.shadow_root.find_element(By.CSS_SELECTOR, "p")` | Văn bản `.text.strip()` của hai phương pháp khớp nhau hoàn toàn trên cả 2 host. |
| 3 | Truy vấn thẻ `<slot name='my-text'>` bằng cả `execute_script()` và `.shadow_root` | `querySelector("slot[name='my-text']")` vs `h.shadow_root.find_element(...)` | Văn bản của thẻ `<slot>` lấy qua JS và Selenium thuần trùng khớp nhau trên cả 2 host. |

---

### Issue 4 – Kiểm thử phủ định & Tính đóng gói DOM (Lê Thị Nga – `Nga Thi Le`)

#### TC04-1: Kiểm tra tính đóng gói DOM khi tìm phần tử Shadow DOM từ Light DOM (Negative)

- **Hàm tự động hóa:** `test_shadow_dom_outer_dom_isolation_negative`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Xác minh cơ chế đóng gói (encapsulation) của Shadow DOM: các lệnh tìm kiếm thông thường từ ngoài Light DOM (`driver.find_element`) không thể xuyên qua ranh giới Shadow Boundary để truy cập trực tiếp phần tử bên trong.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `EC.presence_of_element_located`, `driver.find_element(By.CSS_SELECTOR, ...)`, `pytest.raises(NoSuchElementException)`.
- **Điều kiện tiên quyết:** Trang `/shadowdom` đã tải xong phần tử chủ `my-paragraph`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới `/shadowdom` và chờ thẻ `my-paragraph` xuất hiện | `By.CSS_SELECTOR, "my-paragraph"` | Phần tử chủ tồn tại trên Light DOM. |
| 2 | Gọi trực tiếp `driver.find_element()` để tìm thẻ `<p>` nằm trong `my-paragraph` | `driver.find_element(By.CSS_SELECTOR, "my-paragraph p")` | Trình duyệt không tìm thấy phần tử và ném ra ngoại lệ `NoSuchElementException` đúng kỳ vọng. |

---

#### TC04-2: Xử lý selector không tồn tại và sai cú pháp CSS bên trong `shadow_root` (Negative)

- **Hàm tự động hóa:** `test_shadow_dom_invalid_selector_negative`
- **URL:** `https://the-internet.herokuapp.com/shadowdom`
- **Mục tiêu:** Xác nhận `ShadowRoot` xử lý rõ ràng và ném đúng loại ngoại lệ của Selenium khi truyền vào bộ chọn CSS không khớp phần tử nào hoặc bộ chọn CSS bị sai cú pháp.
- **Hàm / Kỹ thuật Selenium sử dụng:** `WebDriverWait`, `.shadow_root`, `shadow_root.find_element(By.CSS_SELECTOR, ...)`, `pytest.raises(NoSuchElementException)`, `pytest.raises(InvalidSelectorException)`.
- **Điều kiện tiên quyết:** Truy cập được đối tượng `shadow_root` của phần tử `my-paragraph`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Tìm một class CSS không tồn tại bên trong `shadow_root` | `shadow_root.find_element(By.CSS_SELECTOR, ".non-existent-shadow-element")` | Ném ngoại lệ `NoSuchElementException`. |
| 2 | Truyền một chuỗi CSS Selector sai cú pháp vào `shadow_root.find_element()` | `shadow_root.find_element(By.CSS_SELECTOR, "div[invalid==syntax")` | Ném ngoại lệ `InvalidSelectorException`. |