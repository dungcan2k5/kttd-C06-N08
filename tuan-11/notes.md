# Ghi chú Tuần 11 – Refactor kiến trúc Page Object Model (POM)

**Nhóm:** C06-N08  
**Nhánh tuần:** `week-11`

---

## 1. Ghi nhận học tập & Nhật ký sử dụng AI của 5 thành viên

### 1.1. Phùng Dũng (`dungcan2k5`) – _Issue #79: Build BasePage, pytest fixtures & LoginPage using POM_

#### Điều đã học

- Thiết kế và triển khai khung kiến trúc **Page Object Model (POM)** lõi gói gọn hoàn toàn trong thư mục `tuan-11/`:
  - `tuan-11/pages/base_page.py`: Lớp `BasePage` đóng gói tập trung `WebDriverWait` + `expected_conditions` (`open`, `find`, `find_all`, `find_present`, `click`, `type_text`, `get_text`, `wait_for_url_contains`, `take_screenshot`) và bộ helper truy cập Shadow DOM (`get_shadow_root`, `find_in_shadow_root`, `find_all_in_shadow_root`, `get_shadow_text`) với 0 lệnh `time.sleep()`.
  - `tuan-11/conftest.py`: Chuẩn hóa fixture `driver` & `base_url` dùng chung cho toàn bộ bộ test POM trong `tuan-11/` (hỗ trợ `--headless` CLI flag, biến môi trường `HEADLESS=1`, tự bật headless trên CI/Linux, bật `goog:loggingPrefs` cho Auth tests, tự động `quit()` khi teardown và tự đăng ký `tuan-11/` vào `sys.path`).
  - `tuan-11/locators.py`, `tuan-11/pages/login_page.py`, `tuan-11/test_login.py`: Tách toàn bộ locator `/login` vào `LoginLocators` và triển khai trọn 5 ca kiểm thử đăng nhập theo chuẩn POM.
- Khởi tạo sẵn các file khung rỗng cho thành viên khác trong `tuan-11/` (`pages/checkboxes_page.py`, `pages/upload_page.py`, `pages/auth_page.py`, `pages/shadow_dom_page.py`, `test_checkboxes.py`, `test_upload.py`, `test_auth.py`, `test_shadow_dom.py`) và các class locator riêng biệt trong `tuan-11/locators.py` giúp cả nhóm làm song song trên `week-11` hạn chế tối đa xung đột khi merge.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Khi đặt toàn bộ `pages/`, `conftest.py`, `locators.py` và các file `test_*.py` vào bên trong `tuan-11/` (không tạo file cấu hình ở thư mục cha), làm sao để chạy `pytest -v tuan-11/` từ thư mục gốc mà vẫn import được `from pages.login_page import LoginPage` không bị `ModuleNotFoundError`?
- **Tóm tắt câu trả lời:** Pytest luôn nạp `tuan-11/conftest.py` trước khi thu thập các file test bên trong `tuan-11/`. Do đó, chỉ cần bổ sung `os.path.dirname(os.path.abspath(__file__))` vào `sys.path` ngay đầu `tuan-11/conftest.py` là mọi lệnh `pytest tuan-11/` từ gốc hay từ trong `tuan-11/` đều import được `pages` và `locators` mà không cần thêm file ra thư mục gốc.
- **Đánh giá câu trả lời:** Gọn gàng, giữ đúng quy tắc mỗi tuần nằm gọn trong `tuan-XX/`; đã kiểm chứng chạy thực tế `pytest -v --headless tuan-11/` thành công.
- **Điều hiểu thêm:** Bật sẵn `goog:loggingPrefs` (`performance: ALL`) trong `tuan-11/conftest.py` giúp `AuthPage` (Issue #81) tái sử dụng ngay fixture dùng chung mà không cần khai báo lại fixture riêng.

---

### 1.2. Ngô Quyết Thắng (`nqthang05`) – _Issue #80: Refactor Week 6 & Week 7 features to Page Object Model_

#### Điều đã học

- _(TODO: nqthang05 điền nội dung)_

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** _(TODO)_
- **Tóm tắt câu trả lời:** _(TODO)_
- **Đánh giá câu trả lời:** _(TODO)_
- **Điều hiểu thêm:** _(TODO)_

---

### 1.3. Nguyễn Phúc Hưng (`ismehwngg`) – _Issue #81: Refactor Week 8 & Week 9 features to Page Object Model_

#### Điều đã học

- Nắm vững cách tách biệt hoàn toàn locator (`UploadLocators`, `AuthLocators` trong `tuan-11/locators.py`), logic thao tác trang (`UploadPage`, `AuthPage` kế thừa `BasePage`) và kịch bản kiểm thử (`test_upload.py`, `test_auth.py`).
- Biết cách tái sử dụng các phương thức bọc `WebDriverWait` sẵn có của `BasePage` (`open`, `find_present`, `click`, `get_text`) để loại bỏ mã lặp lại và đảm bảo 0 lệnh `time.sleep()`.
- Hiểu cách đọc Chrome Performance Log (`driver.get_log("performance")`) với sự kiện `Network.responseReceived` để xác minh mã trạng thái HTTP `401 Unauthorized` cho các ca kiểm thử sai thông tin ở `/basic_auth` và `/digest_auth`.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Khi refactor `/basic_auth` và `/digest_auth` sang POM, làm sao kiểm tra được ca sai thông tin đăng nhập (HTTP `401`) bằng `driver.get_log("performance")` đã bật sẵn trong `conftest.py`?
- **Tóm tắt câu trả lời:** Parse JSON từ từng bản ghi trong `self.driver.get_log("performance")`, lọc các sự kiện có `method == "Network.responseReceived"` và kiểm tra `endpoint` nằm trong `response["url"]` để trích xuất mã `status` (`401`).
- **Đánh giá câu trả lời:** Chính xác, tận dụng trực tiếp cấu hình `goog:loggingPrefs` có sẵn trong `tuan-11/conftest.py` mà không cần thêm thư viện ngoài.
- **Điều hiểu thêm:** Khi áp dụng POM, file test chỉ cần gọi hàm nghiệp vụ và `assert`, giúp mã nguồn ngắn gọn, dễ đọc và dễ bảo trì khi DOM thay đổi.

---

### 1.4. Lê Thị Nga (`Nga Thi Le`) – _Issue #82: Refactor Week 10 Shadow DOM feature to ShadowDomPage_

#### Điều đã học
- Hiểu cách áp dụng kiến trúc Page Object Model (POM) để tách biệt phần khai báo bộ chọn (`ShadowDomLocators` trong `locators.py`), logic thao tác trang (`ShadowDomPage` kế thừa `BasePage`) và kịch bản kiểm thử (`test_shadow_dom.py`).
- Phân biệt rõ sự khác nhau giữa **Shadow DOM** (bị cô lập bên trong `.shadow_root`, không thể truy vấn trực tiếp từ `driver.find_elements`) và **Light DOM** (các phần tử con nằm trong thẻ host `<my-paragraph>` được chiếu vào `<slot>`).
- Nắm được cách kế thừa các phương thức Explicit Wait (`get_shadow_text`, `find_all_present`) từ `BasePage` thay vì viết lặp lại mã nguồn ở từng file test.

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** Cách refactor bộ kiểm thử Shadow DOM từ tuần 10 sang mô hình Page Object Model (`ShadowDomPage` kế thừa `BasePage`), xử lý lỗi thụt lề (`IndentationError`) và gỡ lỗi khi truy vấn phần tử Light DOM/Shadow DOM trên trang `/shadowdom`.
- **Tóm tắt câu trả lời:** AI hướng dẫn điền `ShadowDomLocators` vào `tuan-11/locators.py`, xây dựng các phương thức đóng gói trong `tuan-11/pages/shadow_dom_page.py`, chuyển đổi các hàm kiểm thử positive/negative sang `tuan-11/test_shadow_dom.py` và điều chỉnh cách truy vấn danh sách `<li>` thuộc Light DOM bên trong shadow host thứ hai.
- **Đánh giá câu trả lời:** Câu trả lời bám sát khung cấu trúc có sẵn của nhóm (`BasePage`, `conftest.py`, `locators.py`), giải thích đúng nguyên nhân lỗi thực tế khi chạy `pytest` và giúp cả 2 test case đạt trạng thái `PASSED`.
- **Điều hiểu thêm:** Trong W3C WebDriver (Selenium 4), việc tìm kiếm bên trong `shadow_root` bắt buộc dùng CSS Selector và chỉ tìm được các phần tử thực sự thuộc Shadow Tree; nội dung phân phối qua thẻ `<slot>` vẫn nằm ở Light DOM của thẻ host.
---

### 1.5. Nguyễn Tiến Dũng (`nguyendung1922005`) – _Issue #83: Verify 3x consecutive stability run & pytest HTML report_

#### Điều đã học

- Nắm vững quy trình kiểm tra tuân thủ kiến trúc **Page Object Model (POM)** trên toàn thư mục `tuan-11/`: xác nhận `pages/`, `conftest.py`, `locators.py` và các file `test_*.py` đều nằm gọn trong `tuan-11/` (không đặt file POM ra thư mục gốc), toàn bộ tương tác Selenium đi qua `WebDriverWait` + `expected_conditions` trong `BasePage` (0 `time.sleep()`, 0 `implicitly_wait()`), và các file kiểm thử không chứa raw locator hay gọi trực tiếp `find_element`.
- Biết cách thực thi kiểm chứng tính ổn định qua **3 lần chạy liên tiếp (3x consecutive stability run)** bằng lệnh chuẩn `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` nhằm phát hiện sớm các lỗi flaky hoặc bất đồng bộ timing trước khi chốt nhánh tuần.
- Hiểu cách đọc và đối chiếu báo cáo `pytest-html` tự chứa (`--self-contained-html`): kiểm tra số lượng ca `Passed` / `Skipped` / `Failed` / `Errors` và thời gian từng test case trong `tuan-11/report.html`.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Khi các Issue của thành viên khác chưa được merge hết vào `week-11`, làm thế nào để kiểm chứng Issue `#83` trên `tuan-11/` và xử lý xung đột khi có thêm PR mới merge vào `week-11`?
- **Tóm tắt câu trả lời:** Merge `origin/week-11` vào nhánh `t11-tiendung`, giữ nguyên phần ghi chú các thành viên đã merge và phần khung `TODO` có `@pytest.mark.skip` của các issue chưa merge, rà soát (audit) lại mã nguồn POM mới tích hợp, chạy lại 3 lượt liên tiếp để cập nhật báo cáo `tuan-11/report.html` và bảng kết quả trong `tuan-11/notes.md`.
- **Đánh giá câu trả lời:** Phù hợp với quy trình làm việc nhóm bằng nhánh riêng (`t11-tiendung` -> `week-11`) và đảm bảo số liệu trong `report.html` luôn khớp với mã nguồn mới nhất trên `week-11`.
- **Điều hiểu thêm:** Nhờ `tuan-11/conftest.py` tự chèn `_WEEK11_DIR` vào `sys.path` và `.gitignore` loại trừ `__pycache__`, việc chạy `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` từ thư mục gốc vừa import được `pages.*` / `locators`, vừa giữ sạch thư mục gốc lẫn `git status`.

---

## 2. Kết quả chạy kiểm chứng ổn định 3 lần liên tiếp (3x Stability Run)

### 2.1. Kết quả rà soát (POM Audit) trong `tuan-11/`

- **Phạm vi thư mục:** Toàn bộ file POM Tuần 11 (`conftest.py`, `locators.py`, `pages/*.py`, `test_*.py`, `notes.md`, `report.html`) đều nằm gọn trong `tuan-11/`; thư mục gốc của repo sạch sẽ, không chứa `pages/`, `conftest.py`, `locators.py` hay file test thừa.
- **Tuân thủ POM & đồng bộ hóa (`tuan-11/`):**
  - `time.sleep()` / `implicitly_wait()`: **0** lần sử dụng trong toàn bộ `tuan-11/`.
  - Raw locator / `find_element()` trực tiếp trong các file `test_*.py`: **0** (`test_login.py`, `test_upload.py`, `test_auth.py` đều gọi qua Page Object `LoginPage`, `UploadPage`, `AuthPage` và các class locator trong `tuan-11/locators.py`).
  - Lỗi timing phát sinh khi chạy thực tế: **0** (cả 11 test case đã triển khai đều chạy ổn định qua 3 lần liên tiếp).
- **Trạng thái các Issue thành viên khác trên `origin/week-11` sau khi merge PR `#93`:**
  - Issue `#79` (`dungcan2k5` – `PR #85`): Đã merge — 5 test case `LoginPage` (`tuan-11/test_login.py`) chạy pass 100%.
  - Issue `#81` (`ismehwngg` – `PR #93`): Đã merge — 2 test case `UploadPage` (`tuan-11/test_upload.py`) và 4 test case `AuthPage` (`tuan-11/test_auth.py`) chạy pass 100%.
  - Các Issue `#80` (`nqthang05` – PR `#94` còn open) và `#82` (`Nga331` – PR `#95` còn open) chưa merge vào `week-11`, do đó **5 test case khung (`TODO`)** trong `test_checkboxes.py` (3) và `test_shadow_dom.py` (2) giữ nguyên trạng thái `SKIPPED`. Cần chạy lại 3x sau khi `#80` và `#82` được merge vào `week-11` trước khi merge `week-11` vào `main`.

### 2.2. Bảng kết quả 3 lần chạy liên tiếp (2026-12-10)

| Lượt chạy | Lệnh thực thi | Kết quả | Thời gian | Ghi chú |
| --- | --- | --- | --- | --- |
| Lần 1 (09:56:59) | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | **11 passed, 5 skipped, 0 failed** (`EXIT_CODE=0`) | `64.01s` | 5 Login + 2 Upload + 4 Auth pass; 5 stub `#80`, `#82` skipped |
| Lần 2 (09:58:04) | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | **11 passed, 5 skipped, 0 failed** (`EXIT_CODE=0`) | `63.83s` | Kết quả đồng nhất 100% với Lần 1 |
| Lần 3 (09:59:09) | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | **11 passed, 5 skipped, 0 failed** (`EXIT_CODE=0`) | `63.37s` | Xuất báo cáo cuối `tuan-11/report.html` (`43,949` bytes) |

- **Xác minh báo cáo HTML (`tuan-11/report.html`):** Sinh lúc `10-Dec-2026 at 10:00:13` bởi `pytest-html v4.2.0` (`--self-contained-html`), ghi nhận `0 Failed, 11 Passed, 5 Skipped, 0 Errors` (`11 tests took 00:01:03.`).
