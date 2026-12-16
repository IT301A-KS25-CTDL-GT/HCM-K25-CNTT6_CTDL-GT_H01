# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên:** Nguyễn Văn Minh Tín
- **Lớp:** K25-CNTT6
- **Link repository:** https://github.com/IT301A-KS25-CTDL-GT/HCM-K25-CNTT6_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://claude.ai/chat/ea2bab07-ef24-3ae1-9257-e21f4555cd54

## 4.6. Hội viên rời hàng chờ

> Chấm trực tiếp trên file fitzone/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file fitzone/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("GY-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có GY-111, hội viên đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng GY-111, GY-222, GY-333; hội viên cuối rời hàng, sau đó thêm GY-444
   roi_hang trả True; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm GY-444: to_list() = ['GY-111', 'GY-222', 'GY-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng GY-111, GY-222; gọi roi_hang("GY-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 hội viên, hội viên đó rời hàng | Đúng | Không có |
| TH3. Hội viên cuối rời hàng, sau đó thêm 1 hội viên mới | Đúng | Không có |
| TH4. Mã hội viên không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trường hợp xấu nhất (node ở cuối hoặc không tồn tại) phải duyệt cả n node. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ thay đổi một số cố định tham chiếu (head hoặc next, tail) và size. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, roi_hang vẫn là O(n) vì vẫn phải tìm tuần tự node có giá trị value. Danh sách liên kết đôi chỉ giúp biết sẵn node đứng trước, trong khi bước gỡ node vốn đã là O(1).