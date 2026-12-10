# Tổng hợp Đặc tả Kịch bản Kiểm thử Tự động (Week 6 – Week 10)

- **Nhóm thực hiện:** Team W2 (`kttd-C06-N08`)
- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Công cụ & Ngôn ngữ:** Python 3, Selenium WebDriver 4, Pytest
- **Cơ chế đồng bộ:** Explicit Wait (`WebDriverWait` + `expected_conditions`)

---

## Hướng dẫn cài đặt & Chạy kiểm thử

### 1. Cài đặt thư viện cần thiết
Mở terminal tại thư mục gốc của dự án và chạy lệnh:
```bash
pip install selenium pytest pytest-html
```

### 2. Các lệnh chạy kiểm thử
- **Chạy từng file kiểm thử theo tuần** (`-v` hiển thị chi tiết từng testcase, `-s` hiển thị các dòng `print()`):
  ```bash
  pytest test_dropdown_checkboxes.py -v -s   # Week 6
  pytest test_dynamic_controls.py -v -s      # Week 7
  pytest test_upload.py test_download.py -v -s  # Week 8
  pytest test_auth.py -v -s                  # Week 9
  pytest test_shadowdom.py -v -s             # Week 10
  ```
- **Chạy toàn bộ các file và xuất báo cáo HTML tổng hợp:**
  ```bash
  pytest -v --html=report.html --self-contained-html
  ```
- **Chạy ở chế độ chạy ngầm (Headless Mode trên Linux/Codespaces/CI):**
  ```bash
  HEADLESS=1 pytest -v
  ```
- **Lưu ý khi quan sát demo trực tiếp:** Trong các file Week 6–9 có đặt sẵn `# time.sleep(1.5)` và `# input(...)` ở dạng comment; nếu cần làm chậm thao tác để quan sát bằng mắt trên trình duyệt, chỉ cần bỏ comment các dòng này. Riêng Week 8 (`test_upload.py`), **TC02** và **TC03** là Fail Case cố tình bắt lỗi hệ thống nên Pytest sẽ báo `FAILED` đúng theo thiết kế.

---

# WEEK 6: Danh sách chọn & Ô đánh dấu (`/dropdown`, `/checkboxes`)

## 1. Các hàm & kỹ thuật sử dụng (Cách dùng & Tác dụng)

| Hàm / Thuộc tính | Cách dùng trong code | Tác dụng & Giải thích |
| :--- | :--- | :--- |
| `Select(element)` | `select_obj = Select(dropdown_element)` | Bọc thẻ HTML `<select>` thành đối tượng `Select` của Selenium để thao tác chọn các `<option>` bên trong. |
| `select_by_value()` | `select_obj.select_by_value("1")` | Chọn `<option>` dựa trên giá trị thuộc tính `value="..."` trong mã HTML. |
| `select_by_visible_text()` | `select_obj.select_by_visible_text("Option 2")` | Chọn `<option>` dựa trên đúng đoạn văn bản hiển thị cho người dùng nhìn thấy trên giao diện. |
| `select_by_index()` | `select_obj.select_by_index(1)` | Chọn `<option>` theo vị trí chỉ số (bắt đầu từ `0`, nên `index=1` là lựa chọn thứ 2). |
| `options` | `len(select_obj.options)` | Trả về danh sách (`list`) toàn bộ các thẻ `<option>` có trong dropdown để đếm số lượng lựa chọn. |
| `first_selected_option` | `select_obj.first_selected_option.text` | Trả về phần tử `<option>` đang được chọn hiện tại để kiểm tra văn bản hoặc trạng thái. |
| `find_elements()` | `driver.find_elements(By.CSS_SELECTOR, "form#checkboxes input")` | Tìm **tất cả** phần tử khớp với bộ chọn CSS và trả về dưới dạng danh sách (`list`). |
| `get_attribute()` | `cb1.get_attribute("type")` | Lấy giá trị thuộc tính HTML của phần tử (ví dụ kiểm tra `type == "checkbox"`). |
| `is_selected()` | `cb1.is_selected()` | Kiểm tra ô checkbox/radio đang được đánh dấu (`True`) hay chưa đánh dấu (`False`). |
| `is_enabled()` | `default_option.is_enabled()` | Kiểm tra phần tử có đang cho phép tương tác (`True`) hay bị vô hiệu hóa `disabled` (`False`). |
| `click()` | `cb1.click()` | Mô phỏng thao tác nhấn chuột trái vào phần tử để bật/tắt trạng thái checkbox. |
| `driver.refresh()` | `driver.refresh()` | Tải lại (F5) trang web hiện tại để kiểm tra dữ liệu có được lưu lại hay bị reset về mặc định. |

## 2. Kịch bản kiểm thử

### Màn hình `/dropdown`
- **Thao tác khởi tạo chung:** Mở `https://the-internet.herokuapp.com/dropdown`, chờ phần tử `#dropdown` sẵn sàng bằng `WebDriverWait` và khởi tạo `Select(dropdown_element)`.

| Mã TC | Hàm Pytest | Phân loại | Thao tác thực hiện trên Dropdown | Kết quả mong đợi |
| :--- | :--- | :--- | :--- | :--- |
| **TC01** | `test_dropdown_default_state` | Positive (UI / State) | 1. Đếm tổng số lựa chọn qua `len(select_obj.options)`.<br>2. Lấy lựa chọn mặc định qua `first_selected_option` và kiểm tra `.text`, `.is_enabled()`. | - Có đúng **3** lựa chọn.<br>- Văn bản mặc định là `"Please select an option"`.<br>- `is_enabled()` trả về `False` (bị vô hiệu hóa, không thể chọn). |
| **TC02** | `test_dropdown_selection_methods` | Positive (Functional) | 1. Gọi `select_by_value("1")`.<br>2. Gọi `select_by_visible_text("Option 2")`.<br>3. Gọi `select_by_index(1)`.<br>*(Sau mỗi bước kiểm tra lại `first_selected_option.text`)*. | - Bước 1: hiển thị `"Option 1"`.<br>- Bước 2: hiển thị `"Option 2"`.<br>- Bước 3: quay về hiển thị `"Option 1"`. |

### Màn hình `/checkboxes`
- **Thao tác khởi tạo chung:** Mở `https://the-internet.herokuapp.com/checkboxes`, chờ và lấy danh sách 2 ô input bằng `find_elements(By.CSS_SELECTOR, "form#checkboxes input")` (`cb1`, `cb2`).

| Mã TC | Hàm Pytest | Phân loại | Thao tác thực hiện trên Checkboxes | Kết quả mong đợi |
| :--- | :--- | :--- | :--- | :--- |
| **TC03** | `test_checkboxes_toggle` | Positive (Happy Path) | 1. Kiểm tra `get_attribute("type") == "checkbox"` và `is_enabled() is True`.<br>2. Kiểm tra trạng thái gốc `is_selected()` của `cb1`, `cb2`.<br>3. Gọi `cb1.click()` và `cb2.click()` để đảo trạng thái. | - Ban đầu: `cb1` chưa tick (`False`), `cb2` đã tick (`True`).<br>- Sau khi click: `cb1` thành `True`, `cb2` thành `False`. |
| **TC04** | `test_checkboxes_not_persisted_after_refresh` | Negative (Non-Persistence) | 1. Click đảo trạng thái cả 2 checkbox (`cb1 -> True`, `cb2 -> False`).<br>2. Gọi `driver.refresh()` để tải lại trang.<br>3. Tìm lại 2 phần tử trên DOM mới và kiểm tra `is_selected()`. | Trạng thái vừa thay đổi bị mất; cả 2 quay về trạng thái mặc định ban đầu (`cb1 == False`, `cb2 == True`). |

---

# WEEK 7: Điều khiển động (`/dynamic_controls`)

## 1. Các hàm & kỹ thuật sử dụng (Cách dùng & Tác dụng)

| Hàm / Thuộc tính | Cách dùng trong code | Tác dụng & Giải thích |
| :--- | :--- | :--- |
| `WebDriverWait()` | `wait = WebDriverWait(driver, 10)` | Khởi tạo bộ chờ tường minh (Explicit Wait), tự động thăm dò điều kiện tối đa 10 giây và đi tiếp ngay khi thỏa mãn. |
| `EC.element_to_be_clickable()` | `wait.until(EC.element_to_be_clickable(btn_locator))` | Chờ phần tử vừa hiển thị trên giao diện vừa ở trạng thái kích hoạt (không bị `disabled`) rồi mới bấm hoặc nhập. |
| `EC.invisibility_of_element_located()` | `wait.until(EC.invisibility_of_element_located(loading_locator))` | Chờ thanh xoay `#loading` biến mất hoặc chờ thẻ `<input type="checkbox">` bị xóa hẳn khỏi cây DOM. |
| `EC.text_to_be_present_in_element()` | `wait.until(EC.text_to_be_present_in_element(message_locator, "It's gone!"))` | Chờ cho đến khi đoạn thông báo kết quả (như `"It's gone!"`, `"It's back!"`, `"It's enabled!"`) xuất hiện trong thẻ `#message`. |
| Lớp chờ tự viết (`__call__`) | `class element_to_be_disabled:`<br>`def __call__(self, driver): ...` | Tự định nghĩa điều kiện chờ tùy chỉnh cho `WebDriverWait` (do Selenium không có sẵn `element_to_be_disabled`), lặp lại cho tới khi `element.is_enabled()` trả về `False`. |
| `is_enabled()` | `input_box.is_enabled()` | Kiểm tra ô nhập liệu đang bị khóa (`False`) hay đã mở khóa cho phép gõ chữ (`True`). |
| `send_keys()` | `enabled_input.send_keys("Selenium Dynamic Controls")` | Nhập chuỗi ký tự từ bàn phím vào ô văn bản sau khi đã mở khóa. |

## 2. Kịch bản kiểm thử trên `/dynamic_controls`
- **Thao tác khởi tạo chung:** Mở `https://the-internet.herokuapp.com/dynamic_controls` và khởi tạo `wait = WebDriverWait(driver, 10)`.

| Mã TC | Hàm Pytest | Phân loại | Thao tác thực hiện | Kết quả mong đợi |
| :--- | :--- | :--- | :--- | :--- |
| **TC01** | `test_dynamic_checkbox_remove_and_add` | Positive (DOM Manipulation) | 1. Kiểm tra checkbox tồn tại và nút hiện `"Remove"`.<br>2. Bấm **Remove**, chờ `#loading` và checkbox biến mất.<br>3. Bấm **Add**, chờ `#loading` ẩn và checkbox xuất hiện lại. | - Sau Remove: checkbox biến mất khỏi DOM, hiện `"It's gone!"`, nút đổi thành `"Add"`.<br>- Sau Add: checkbox khôi phục (`is_enabled() == True`), hiện `"It's back!"`. |
| **TC02** | `test_dynamic_input_enable_and_send_keys` | Positive (Functional) | 1. Kiểm tra ô input ban đầu bị khóa (`is_enabled() == False`).<br>2. Bấm **Enable**, chờ `#loading` biến mất.<br>3. Nhập `"Selenium Dynamic Controls"` bằng `send_keys()`. | - Ô input mở khóa (`is_enabled() == True`), hiện `"It's enabled!"`.<br>- Giá trị trong ô khớp `"Selenium Dynamic Controls"`. |
| **TC03** | `test_dynamic_input_disable_with_custom_wait` | Positive (Custom Wait) | 1. Bấm **Enable** và nhập sẵn chuỗi `"Du lieu da nhap"`.<br>2. Bấm **Disable** và chờ bằng lớp tự viết `element_to_be_disabled` (`__call__`).<br>3. Kiểm tra trạng thái khóa và dữ liệu bên trong ô. | - Ô input chuyển về `is_enabled() == False`, hiện `"It's disabled!"`.<br>- Dữ liệu `"Du lieu da nhap"` vẫn giữ nguyên không bị mất. |
| **TC04** | `test_dynamic_input_send_keys_when_disabled_negative` | Negative (Error Handling) | 1. Giữ nguyên trạng thái mặc định (không bấm **Enable**).<br>2. Gọi trực tiếp `input_box.send_keys("Nhap khi dang khoa")` trong khối `pytest.raises(ElementNotInteractableException)`. | Selenium chặn thao tác và ném ra ngoại lệ `ElementNotInteractableException`; ô input vẫn rỗng `""`. |
| **TC05** | `test_dynamic_controls_not_persisted_after_refresh` | Negative (Non-Persistence) | 1. Bấm **Remove** xóa checkbox và bấm **Enable** mở khóa ô input.<br>2. Gọi `driver.refresh()` tải lại trang.<br>3. Kiểm tra lại trạng thái cả 2 khu vực. | Thay đổi không được lưu: checkbox xuất hiện lại (`True`), ô input bị khóa lại (`False`), thông báo `#message` biến mất. |

---

# WEEK 8: Đẩy & Tải File (`/upload`, `/download`)

## 1. Các hàm & kỹ thuật sử dụng (Cách dùng & Tác dụng)

| Hàm / Thuộc tính | Cách dùng trong code | Tác dụng & Giải thích |
| :--- | :--- | :--- |
| `ChromeOptions()` | `chrome_options = webdriver.ChromeOptions()` | Tạo đối tượng cấu hình tùy chỉnh cho trình duyệt Chrome trước khi khởi chạy. |
| `add_experimental_option()` | `chrome_options.add_experimental_option("prefs", prefs)` | Truyền bộ cấu hình `prefs` (`download.default_directory`, `download.prompt_for_download: False`) để Chrome tự động lưu tệp tải về mà không bật hộp thoại hỏi nơi lưu của Windows/Linux. |
| `os.path.abspath()` | `file_path = os.path.abspath(str(test_file))` | Chuyển đường dẫn tương đối thành đường dẫn tuyệt đối đầy đủ (ví dụ `C:\...\file.txt`), bắt buộc phải dùng khi truyền tệp vào `send_keys()` của Selenium. |
| `os.path.exists()` | `os.path.exists(expected_path)` | Kiểm tra tệp nguồn có tồn tại trước khi upload hoặc xác nhận tệp đã tải về thành công trong thư mục đích. |
| `os.path.getsize()` | `os.path.getsize(expected_path) > 0` | Kiểm tra dung lượng tệp tải về lớn hơn `0` bytes để đảm bảo tệp không bị rỗng hoặc lỗi. |
| `send_keys()` | `file_input.send_keys(file_path)` | Gửi trực tiếp đường dẫn tuyệt đối của tệp vào thẻ `<input type="file">` để chọn tệp mà không cần mở cửa sổ File Explorer. |
| `WebDriverWait()` | `wait.until(lambda _: os.path.exists(expected_path) and not os.path.exists(expected_path + ".crdownload"))` | Chờ quá trình tải tệp hoàn tất hoàn toàn (tệp đã xuất hiện và tệp tải tạm `.crdownload` của Chrome đã biến mất). |

## 2. Kịch bản kiểm thử

### Màn hình `/upload` (`test_upload.py`)
- **Thao tác khởi tạo chung:** Mở `https://the-internet.herokuapp.com/upload`, chuẩn bị tệp thử nghiệm trong thư mục tạm `tmp_path` (nếu có).

| Mã TC | Hàm Pytest | Phân loại | Thao tác thực hiện trên `/upload` | Kết quả mong đợi & Trạng thái Pytest |
| :--- | :--- | :--- | :--- | :--- |
| **TC01** | `test_upload_valid_file` | Positive (Happy Path) | 1. Tạo tệp `kiem_thu_nhom08.txt`, lấy đường dẫn qua `os.path.abspath()`.<br>2. Truyền vào `#file-upload` bằng `send_keys()` và bấm `#file-submit`. | Hiển thị tiêu đề `"File Uploaded!"` và `#uploaded-files` khớp `"kiem_thu_nhom08.txt"` (**PASSED**). |
| **TC02** | `test_upload_empty_file_fail_case` | Negative (Fail Case) | Để trống ô chọn tệp (không gọi `send_keys()`), bấm trực tiếp nút `#file-submit`. | Kỳ vọng hiện `"No file was chosen"`, nhưng thực tế server lỗi 500 `"Internal Server Error"` (**FAILED**). |
| **TC03** | `test_upload_invalid_file_fail_case` | Negative (Fail Case) | Tạo tệp thực thi giả `virus_gia.exe`, truyền vào `#file-upload` và bấm `#file-submit`. | Kỳ vọng hệ thống chặn và báo `"Unsupported file format"`, nhưng trang mẫu vẫn cho tải lên `"File Uploaded!"` (**FAILED**). |

### Màn hình `/download` (`test_download.py`)
- **Thao tác khởi tạo chung:** Cấu hình `ChromeOptions` tự động lưu tệp về `tmp_path`, mở `https://the-internet.herokuapp.com/download`.

| Mã TC | Hàm Pytest | Phân loại | Thao tác thực hiện trên `/download` | Kết quả mong đợi & Trạng thái Pytest |
| :--- | :--- | :--- | :--- | :--- |
| **TC04** | `test_download_first_file` | Positive (Happy Path) | 1. Lấy danh sách liên kết tệp `#content .example a`, chọn tệp đầu tiên (ưu tiên `.txt`).<br>2. Click tải về và chờ bằng `WebDriverWait` + `os.path.exists()`. | Tệp lưu tự động vào thư mục đích, không còn đuôi `.crdownload`, dung lượng `> 0` bytes (**PASSED**). |
| **TC05** | `test_download_second_file` | Positive (Functional) | Chọn liên kết tệp thứ hai (ưu tiên định dạng khác `.txt`), click tải về và kiểm tra trên ổ đĩa. | Tệp thứ hai tồn tại trong thư mục tải xuống, dung lượng `> 0` bytes và khớp tên gốc (**PASSED**). |
| **TC06** | `test_download_non_existent_file_negative` | Negative (Error Handling) | Điều hướng thẳng tới URL không tồn tại `.../download/tep_khong_ton_tai_99999.txt`. | Máy chủ trả về trang lỗi (`"Not Found"`) và `os.path.exists()` trả về `False` — không lưu tệp rác (**PASSED**). |

---

# WEEK 9: Xác thực Basic & Digest (`/basic_auth`, `/digest_auth`)

## 1. Các hàm & kỹ thuật sử dụng (Cách dùng & Tác dụng)

| Hàm / Thuộc tính | Cách dùng trong code | Tác dụng & Giải thích |
| :--- | :--- | :--- |
| `driver.get("https://user:pass@...")` | `driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")` | Nhúng trực tiếp tài khoản và mật khẩu vào URL để trình duyệt tự động gửi thông tin xác thực HTTP Basic/Digest mà không cần thao tác trên popup hệ thống. |
| `driver.title` | `assert driver.title == "The Internet"` | Lấy tiêu đề tab hiện tại của trình duyệt để xác nhận đã vào đúng trang bên trong hay đang ở trang lỗi. |
| `driver.page_source` | `assert "Congratulations" in driver.page_source` | Lấy toàn bộ mã nguồn HTML hiện tại của trang để kiểm tra sự xuất hiện (hoặc vắng mặt) của nội dung bảo mật. |
| `driver.current_url` | `assert driver.current_url == f"{BASE_URL}/{endpoint}"` | Lấy địa chỉ URL thực tế trên thanh địa chỉ sau khi điều hướng (trình duyệt tự ẩn phần `admin:admin@` sau khi xác thực xong). |
| `driver.find_element()` & `.text` | `driver.find_element(By.CSS_SELECTOR, ".example p").text` | Định vị thẻ tiêu đề `h3` và đoạn văn bản `.example p`, trích xuất chuỗi nội dung hiển thị để đối chiếu. |
| `driver.get_log("performance")` | `logs = driver.get_log("performance")` | Đọc nhật ký mạng (Chrome DevTools Performance Log) để bóc tách mã trạng thái HTTP thực tế (`200 OK` hoặc `401 Unauthorized`) từ server trả về. |
| `@pytest.mark.parametrize` | `@pytest.mark.parametrize("endpoint", ["basic_auth", "digest_auth"])` | Tham số hóa hàm kiểm thử để dùng chung 1 đoạn logic cho cả 2 endpoint `/basic_auth` và `/digest_auth`, tránh lặp code. |

## 2. Kịch bản kiểm thử trên `/basic_auth` & `/digest_auth` (`test_auth.py`)
- **Thao tác khởi tạo chung:** Xóa log mạng cũ bằng `driver.get_log("performance")`, điều hướng tới endpoint tương ứng (`/basic_auth` hoặc `/digest_auth`), kiểm tra nội dung giao diện và mã HTTP response.

| Mã TC | Hàm Pytest & Tham số | Phân loại | Dữ liệu đầu vào (URL) | Kết quả mong đợi |
| :--- | :--- | :--- | :--- | :--- |
| **TC01**<br>**TC02** | `test_auth_valid[basic_auth]`<br>`test_auth_valid[digest_auth]` | Positive | Truyền tài khoản hợp lệ:<br>`https://admin:admin@.../{endpoint}` | - Nhận mã HTTP `200`.<br>- `h3.text` là `"Basic Auth"` / `"Digest Auth"`.<br>- `.example p` chứa `"Congratulations! You must have the proper credentials."`.<br>- `driver.title == "The Internet"`. |
| **TC03**<br>**TC04** | `test_auth_invalid[basic_auth]`<br>`test_auth_invalid[digest_auth]` | Negative | Truyền tài khoản sai:<br>`https://wrong:wrong@.../{endpoint}` | - Server từ chối với mã HTTP `401`.<br>- `"Congratulations"` không có trong `page_source`.<br>- `driver.title != "The Internet"`. |
| **TC05**<br>**TC06** | `test_auth_no_credentials[basic_auth]`<br>`test_auth_no_credentials[digest_auth]` | Negative | Truy cập ẩn danh không kèm tài khoản:<br>`https://.../{endpoint}` | - Server từ chối truy cập với mã HTTP `401`.<br>- `"Congratulations"` không xuất hiện trong `page_source`. |

---

# WEEK 10: Shadow DOM (`/shadowdom`)

## 1. Các hàm & kỹ thuật sử dụng (Cách dùng & Tác dụng)

| Hàm / Thuộc tính | Cách dùng trong code | Tác dụng & Giải thích |
| :--- | :--- | :--- |
| `shadow_host.shadow_root` | `shadow_root = shadow_host.shadow_root` | API chuẩn của Selenium 4 dùng để mở quyền truy cập vào cây DOM đóng gói (Shadow Root) bên trong phần tử chủ `<my-paragraph>`. |
| `find_element(By.CSS_SELECTOR, ...)` | `shadow_root.find_element(By.CSS_SELECTOR, "p")` | Tìm 1 phần tử nằm **bên trong** `shadow_root` bằng CSS Selector (lưu ý: Shadow DOM chỉ hỗ trợ CSS Selector, không hỗ trợ XPath). |
| `find_elements(By.CSS_SELECTOR, ...)` | `shadow_root.find_elements(By.CSS_SELECTOR, "slot")` | Tìm danh sách tất cả phần tử khớp bộ chọn CSS bên trong `shadow_root` hoặc bên trong danh sách `<ul>`. |
| `.text` & `get_attribute("textContent")` | `paragraph.text.strip()`<br>`slot_element.get_attribute("textContent")` | `.text` lấy văn bản hiển thị thực tế trên màn hình (nội dung đã được chiếu qua `<slot>`); `get_attribute("textContent")` lấy chuỗi dự phòng mặc định (`"My default text"`) nằm gốc trong thẻ `<slot>`. |
| `driver.execute_script()` | `driver.execute_script("return arguments[0].assignedElements({flatten: true});", slot_el)` | Thực thi mã JavaScript trực tiếp trên trình duyệt để lấy danh sách các phần tử thực tế từ Light DOM được chiếu vào thẻ `<slot>`, hoặc truy vấn `arguments[0].shadowRoot.querySelector(...)` để đối chiếu chéo với Selenium. |
| `pytest.raises(...)` | `with pytest.raises(NoSuchElementException):` | Khẳng định đoạn code bên trong bắt buộc phải ném ra ngoại lệ chỉ định (dùng để kiểm tra tính đóng gói của Shadow DOM và lỗi sai cú pháp CSS). |

## 2. Kịch bản kiểm thử trên `/shadowdom` (`test_shadowdom.py`)
- **Thao tác khởi tạo chung:** Mở `https://the-internet.herokuapp.com/shadowdom` và chờ các phần tử chủ `<my-paragraph>` xuất hiện bằng `WebDriverWait`.

| Mã TC | Hàm Pytest (Phụ trách) | Phân loại | Thao tác thực hiện trên `/shadowdom` | Kết quả mong đợi |
| :--- | :--- | :--- | :--- | :--- |
| **TC01-1** | `test_shadow_dom_smoke_primary_text`<br>*(Phùng Dũng – Issue 1)* | Positive (Smoke) | Truy cập `shadow_host.shadow_root` của `<my-paragraph>` đầu tiên, tìm thẻ `<p>` và đọc `.text`. | Truy cập được `.shadow_root` và lấy đúng chuỗi `"Let's have some different text!"`. |
| **TC01-2** | `test_shadow_dom_host_and_slot_structure`<br>*(Phùng Dũng – Issue 1)* | Positive (Smoke / UI) | Kiểm tra tiêu đề `h1`, đếm số lượng `<my-paragraph>` và kiểm tra thẻ `<slot name='my-text'>`. | - `h1.text == "Simple template"`, có đúng **2** `<my-paragraph>`.<br>- Thẻ `<slot>` có `name="my-text"` và `textContent` gốc là `"My default text"`. |
| **TC02-1** | `test_shadow_dom_multiple_elements_and_slots`<br>*(Ngô Quyết Thắng – Issue 2)* | Positive (Functional) | Dùng `find_elements` lấy các thẻ `<slot>` ở cả 2 host và gọi `assignedElements({flatten: true})`. | - Host 1: `<slot>` nhận chiếu **1 thẻ `<span>`** chứa `"Let's have some different text!"`.<br>- Host 2: `<slot>` nhận chiếu **1 thẻ danh sách `<ul>`**. |
| **TC02-2** | `test_shadow_dom_nested_list_items`<br>*(Ngô Quyết Thắng – Issue 2)* | Positive (Functional) | Từ thẻ `<ul>` được chiếu ở Host 2, dùng `find_elements(By.CSS_SELECTOR, "li")` lấy các mục con. | Tìm thấy đúng **2** thẻ `<li>` với nội dung lần lượt: `["Let's have some different text!", "In a list!"]`. |
| **TC03** | `test_shadow_dom_js_execute_script_parity`<br>*(Nguyễn Phúc Hưng – Issue 3)* | Positive (Cross-Check) | Truy vấn `<p>` và `<slot>` trên cả 2 host bằng cả `execute_script("...shadowRoot.querySelector...")` và `.shadow_root`. | Văn bản lấy qua JavaScript và API `.shadow_root` của Selenium khớp nhau 100% trên cả 2 host. |
| **TC04-1** | `test_shadow_dom_outer_dom_isolation_negative`<br>*(Lê Thị Nga – Issue 4)* | Negative (Isolation) | Gọi trực tiếp `driver.find_element(By.CSS_SELECTOR, "my-paragraph p")` từ ngoài Light DOM (không qua `.shadow_root`). | Selenium không thể xuyên qua ranh giới Shadow DOM và ném ra `NoSuchElementException`. |
| **TC04-2** | `test_shadow_dom_invalid_selector_negative`<br>*(Lê Thị Nga – Issue 4)* | Negative (Error Handling) | Truyền selector không tồn tại (`.non-existent-shadow-element`) và selector sai cú pháp (`div[invalid==syntax`) vào `shadow_root.find_element()`. | Lần lượt ném ra `NoSuchElementException` và `InvalidSelectorException` đúng kỳ vọng. |