# Ghi chú Tuần 10 (W2) – Kiểm thử Shadow DOM (`/shadowdom`)

**Nhóm:** C06-N08  
**Nhánh tuần:** `week-10`

---

## 1. Ghi nhận học tập & Nhật ký sử dụng AI của 5 thành viên

### 1.1. Phùng Dũng (`dungcan2k5`) – _Issue 1: Setup Shadow DOM test structure & smoke test_

#### Điều đã học

- Nắm vững cấu trúc đóng gói của **Shadow DOM** trên trang `/shadowdom`: thẻ tùy biến `<my-paragraph>` đóng vai trò là **Shadow Host** gắn `open` Shadow Root từ `<template id="my-paragraph">` chứa `<p><slot name="my-text">My default text</slot></p>`.
- Biết cách sử dụng thuộc tính `.shadow_root` chuẩn của **Selenium 4** (không cần dùng JS hack cho thao tác cơ bản) kết hợp `WebDriverWait` + `By.CSS_SELECTOR` để truy xuất phần tử bên trong Shadow Root mà không dùng `time.sleep()`.
- Hiểu sự khác biệt giữa nội dung hiển thị được chiếu qua slot (`paragraph.text` trả về `"Let's have some different text!"`) và nội dung fallback mặc định nằm trong thẻ `<slot>` (`slot.text` trả về `"My default text"`).
- Tổ chức sẵn khung nhánh `week-10`, bộ khung hàm rỗng trong `tuan-10/test_shadow_dom.py` và các mục riêng trong `tuan-10/notes.md` để 5 thành viên làm song song trên nhánh riêng và merge vào `week-10` hạn chế tối đa xung đột.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Trong Selenium 4, khi truy cập `.shadow_root` của `<my-paragraph>` trên trang `/shadowdom`, `p.text` và `slot.text` trả về giá trị gì và tại sao `WebDriverWait` cần dùng `By.CSS_SELECTOR` bên trong shadow root?
- **Tóm tắt câu trả lời:** `shadow_root.find_element()` trong WebDriver W3C ưu tiên `By.CSS_SELECTOR` (XPath không được hỗ trợ trực tiếp bên trong `ShadowRoot`). Trên `/shadowdom`, `p.text` trả về chuỗi đã được render từ nội dung projected slot (`"Let's have some different text!"`), còn `slot.text` trả về chuỗi fallback mặc định (`"My default text"`).
- **Đánh giá câu trả lời:** Chính xác, đã kiểm chứng trực tiếp bằng việc chạy `pytest -v tuan-10/test_shadow_dom.py` trên Chrome thực tế.
- **Điều hiểu thêm:** Không dùng `By.XPATH` bên trong `shadow_root` vì WebDriver sẽ báo lỗi `InvalidArgumentException` / không hỗ trợ; luôn dùng `By.CSS_SELECTOR`.

---

### 1.2. Ngô Quyết Thắng (`nqthang05`) – _Issue 2: Automate multiple elements & slot assertions in Shadow DOM_

#### Điều đã học

- Hiểu rõ cơ chế chiếu nội dung (**Slot Projection**) trong Web Component: trên trang `/shadowdom`, các thẻ `<span>`, `<ul>`, `<li>` thực chất nằm ở **Light DOM** và được chiếu vào thẻ `<slot name="my-text">` bên trong Shadow Root, do đó nếu gọi `shadow_root.find_elements(By.CSS_SELECTOR, "li")` trực tiếp sẽ trả về danh sách rỗng.
- Biết cách kết hợp `shadow_root.find_elements(By.CSS_SELECTOR, "slot")` với API chuẩn DOM `slot.assignedElements({flatten: true})` thông qua `driver.execute_script()` để trích xuất chính xác các node thực tế từ Light DOM được chiếu vào từng `<slot>` và duyệt lấy danh sách `<li>` bên trong `<ul>`.
- Nắm vững kỹ thuật đồng bộ hóa động bằng `WebDriverWait` mà không dùng `time.sleep()`: viết điều kiện chờ đủ số lượng shadow host (`len(...) >= 2`) thay vì chỉ dùng `EC.presence_of_all_elements_located` (vốn trả về ngay khi tìm thấy 1 phần tử), đồng thời bắt các ngoại lệ đặc thù của Shadow DOM trong Selenium 4 gồm `DetachedShadowRootException`, `NoSuchShadowRootException` và `StaleElementReferenceException`.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Làm sao để truy xuất và kiểm tra chính xác số lượng, nội dung các phần tử (`<span>`, `<ul>`, `<li>`) được chiếu qua thẻ `<slot>` trong Shadow DOM bằng `find_elements` và `WebDriverWait` (không dùng `time.sleep()`), đồng thời xử lý đúng các ngoại lệ của Shadow Root trong Selenium 4?
- **Tóm tắt câu trả lời:** AI hướng dẫn tách biệt phần tử nằm trong Shadow Root (`<slot>`) và phần tử nằm ở Light DOM được chiếu vào slot: dùng `shadow_host.shadow_root.find_elements(By.CSS_SELECTOR, "slot")` để lấy danh sách `<slot>`, sau đó gọi `arguments[0].assignedElements({flatten: true})` để lấy các node được chiếu vào và trích xuất từng `<li>`. Ngoài ra, AI chỉ ra lỗi tên ngoại lệ `ShadowRootDetachedException` (tên chuẩn trong Selenium 4 là `DetachedShadowRootException`) và tối ưu điều kiện `WebDriverWait` chờ đủ 2 shadow host.
- **Đánh giá câu trả lời:** Chính xác, giải thích rõ bản chất Light DOM và Shadow Root, giúp xử lý triệt để lỗi `ImportError` và loại bỏ nguy cơ flaky test khi chờ nhiều phần tử.
- **Điều hiểu thêm:** Trong `selenium.common.exceptions` của Selenium 4, ngoại lệ khi Shadow Root bị tách khỏi DOM có tên là `DetachedShadowRootException`; đồng thời `EC.presence_of_all_elements_located` chỉ đảm bảo có ít nhất 1 phần tử xuất hiện chứ không đảm bảo đủ tổng số phần tử kỳ vọng.

---

### 1.3. Nguyễn Phúc Hưng (`ismehwngg`) – _Issue 3: Implement Shadow DOM traversal via JavaScript execute_script_

#### Điều đã học

- Hiểu cách truy cập phần tử bên trong **Shadow DOM** bằng JavaScript thông qua `driver.execute_script("return arguments[0].shadowRoot.querySelector(...)", host)`, hữu ích khi cần hỗ trợ trình duyệt/driver cũ hoặc truy vấn DOM phức tạp.
- Biết cách đối chiếu chéo (cross-validate) văn bản trích xuất từ JS `execute_script` với API gốc `.shadow_root` của Selenium 4 để đảm bảo cả hai phương pháp trả về cùng một kết quả cho cả thẻ `<p>` (projected text) và `<slot name="my-text">` (fallback text).
- Nắm được cách bọc cả lời gọi `execute_script` lẫn `shadow_root.find_element` trong `WebDriverWait` (dùng `lambda`) để tránh lỗi đồng bộ hóa mà không cần `time.sleep()`.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Khi dùng `driver.execute_script("return arguments[0].shadowRoot.querySelector('p')", host)` kết hợp với `WebDriverWait` trong vòng lặp `for`, cần lưu ý gì để không bị lỗi biến vòng lặp (closure) và đảm bảo đối chiếu chính xác với `.shadow_root`?
- **Tóm tắt câu trả lời:** Trong vòng lặp `for`, cần truyền biến mặc định `h=host` vào `lambda d, h=host: ...` để tránh lỗi closure, đồng thời kiểm tra `arguments[0].shadowRoot && ...` để `WebDriverWait` tiếp tục chờ nếu shadow root chưa kịp gắn vào DOM.
- **Đánh giá câu trả lời:** Chính xác, giúp code chạy ổn định qua cả 2 shadow host mà không cần dùng `time.sleep()`.
- **Điều hiểu thêm:** Giá trị trả về của `execute_script` khi truy vấn một DOM node là một `WebElement` chuẩn của Selenium, nên có thể gọi trực tiếp `.text.strip()` để so sánh với kết quả từ `.shadow_root`.

---

### 1.4. Lê Thị Nga (`Nga Thi Le`) – _Issue 4: Add negative & DOM isolation test cases for Shadow DOM_

#### Điều đã học
- Hiểu rõ cơ chế đóng gói (DOM encapsulation) của Shadow DOM: các selector thông thường từ outer DOM (`driver.find_element()`) không thể truy cập trực tiếp các phần tử nằm bên trong `shadow_root` mà sẽ ném ra `NoSuchElementException`.
- Phân biệt được các phần tử thuộc Light DOM (truyền qua `<slot>`) và phần tử thực sự nằm trong `shadow_root`.
- Biết cách kiểm thử negative case với `pytest.raises(...)` cho cả selector không tồn tại (`NoSuchElementException`) và selector sai cú pháp (`InvalidSelectorException`) bên trong `shadow_root`, kết hợp `WebDriverWait` thay cho `time.sleep()`.

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** Cách viết test case kiểm thử tính cô lập (DOM isolation) và các trường hợp negative (selector không tồn tại / sai cú pháp) cho Shadow DOM bằng pytest và Selenium, cũng như cách xử lý khi `driver.find_element("my-paragraph ul")` không ném ra `NoSuchElementException`.
- **Tóm tắt câu trả lời:** AI cung cấp cấu trúc hàm sử dụng `pytest.raises(NoSuchElementException)` và `pytest.raises(InvalidSelectorException)`, đồng thời giải thích thẻ `<ul>` nằm ở Light DOM (qua `<slot>`), cần truy vấn thẻ `<p>` nằm thực sự bên trong `shadow_root` để kiểm chứng tính đóng gói.
- **Đánh giá câu trả lời:** Chính xác, bám sát cấu trúc file `test_shadow_dom.py` của nhóm và giải quyết đúng nguyên nhân khiến test case ban đầu bị fail.
- **Điều hiểu thêm:** Hiểu rõ sự khác biệt giữa Light DOM và Shadow Tree khi kiểm thử các Web Component có sử dụng `<slot>`.

---

### 1.5. Nguyễn Tiến Dũng (`nguyendung1922005`) – _Issue 5: Run full regression suite (T6–T10) & verify HTML report_

#### Điều đã học

- _(TODO: nguyendung1922005 điền nội dung)_

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** _(TODO)_
- **Tóm tắt câu trả lời:** _(TODO)_
- **Đánh giá câu trả lời:** _(TODO)_
- **Điều hiểu thêm:** _(TODO)_

---

## 2. Tổng hợp kết quả chạy Regression (T6–T10)

_(TODO: nguyendung1922005 cập nhật kết quả sau khi toàn bộ PR của 5 thành viên được merge vào `week-10`)_

```bash
pytest -v tuan-05 tuan-07 tuan-08 tuan-09 tuan-10/test_shadow_dom.py --html=tuan-10/report.html --self-contained-html