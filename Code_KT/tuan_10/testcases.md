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