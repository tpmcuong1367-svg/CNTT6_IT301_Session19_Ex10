# PHAN_TICH - Bảng thi đua và danh bạ tài xế FUTA

## 1. Input / Output

Mỗi tài xế là tuple `(mã, tên gọi, số chuyến, điểm hài lòng)`.

| Hàm | Input | Output (trường hợp thường) | Trường hợp bẫy |
|---|---|---|---|
| `valid_drivers(drivers)` | list tuple tài xế | `(list hợp lệ, list thông báo)`, cả hai giữ thứ tự ban đầu | Điểm ngoài 0 đến 5: `Bỏ qua TX999: điểm 5.5`. Số chuyến âm: `Bỏ qua TX888: số chuyến -2`. Kiểm tra điểm trước, số chuyến sau, nên bản ghi sai cả hai chỉ báo điểm (Bẫy 3) |
| `rank_drivers(drivers, rule)` | list tuple, chuỗi quy tắc | list mã tài xế theo quy tắc | Quy tắc viết hoa, thừa khoảng trắng vẫn nhận (qua `normalize`). Quy tắc sai: chuỗi `Quy tắc không hợp lệ: doanh thu` (Bẫy 4). Ba tầng bằng nhau: mã nhỏ trước (Bẫy 1). Danh bạ cùng tên: mã tăng dần (Bẫy 2). List đầu vào không đổi (Bẫy 5) |
| `board(drivers, rule, k)` | list tuple, chuỗi quy tắc, số nguyên k | list dòng: k dòng đầu dạng `1. TX098 Hưng 4.9 điểm, 61 chuyến`, rồi các dòng `Bỏ qua ...` | Quy tắc sai: list một dòng `Quy tắc không hợp lệ: ...`. `k <= 0`: không có dòng xếp hạng, chỉ còn các dòng `Bỏ qua`. `k` lớn hơn số tài xế: lấy hết. Bản ghi lỗi không vào bảng, nằm cuối theo thứ tự ban đầu |

## 2. Quy tắc thi đua: một lượt khóa tuple

```python
sorted(drivers, key=lambda tai_xe: (-tai_xe[3], -tai_xe[2], tai_xe[0]))
```

Khóa là `(-điểm, -số chuyến, mã)`. Điểm và số chuyến là số, nên đổi dấu thì đảo được chiều: điểm cao nhất thành `-điểm` nhỏ nhất và đứng đầu. Mã tăng dần giữ nguyên. Python so tuple từng phần tử, nên khóa này đúng ba tầng: điểm giảm, rồi số chuyến giảm, rồi mã tăng. Chỉ cần một lượt `sorted` và không dùng `reverse=True`, nên không đảo nhầm mã (đúng lỗi năm ngoái).

## 3. Danh bạ: hai lượt, dựa vào tính ổn định

Tên gọi là chuỗi, không đổi dấu được, nên không thể làm bằng một khóa tuple có chiều giảm cho tên và tăng cho mã. Cách làm:
- Lượt 1: xếp theo mã tăng dần (`key = mã`).
- Lượt 2: xếp theo tên gọi giảm dần (`key = tên`, `reverse=True`).

Lượt 1 phải đứng trước, lượt 2 sau vì `sorted` ổn định (kể cả khi có `reverse=True`): các phần tử bằng nhau ở khóa của lượt 2 giữ nguyên thứ tự ở kết quả của lượt trước. Lượt 2 xếp theo tên nên các tài xế cùng tên vẫn đứng theo thứ tự mã tăng dần mà lượt 1 đã tạo ra. Nếu làm ngược (tên trước, mã sau) thì lượt mã sẽ phá thứ tự tên.

Chạy tay trên sáu tài xế hợp lệ của kịch bản (thứ tự đầu vào: TX204, TX117, TX098, TX309, TX221, TX150):

| Bước | Kết quả |
|---|---|
| Lượt 1: xếp theo mã tăng | TX098 (Hưng), TX117 (Khang), TX150 (Minh), TX204 (Minh), TX221 (Yến), TX309 (Lan) |
| Lượt 2: xếp theo tên giảm (Yến > Minh > Lan > Khang > Hưng), cùng tên giữ thứ tự lượt 1 | TX221, TX150, TX204, TX309, TX117, TX098 |

Kết quả đúng: `['TX221', 'TX150', 'TX204', 'TX309', 'TX117', 'TX098']`.

Nếu dùng `sorted(drivers, key=lambda d: (d[1], d[0]), reverse=True)` thì `reverse=True` đảo luôn cả mã: kết quả sai là `['TX221', 'TX204', 'TX150', 'TX309', 'TX117', 'TX098']`, hai tài xế tên Minh bị đảo thành TX204 rồi TX150 (đúng ra là TX150 rồi TX204).

## 4. Giải thuật board

- B1: chuẩn hóa quy tắc bằng `normalize`.
- B2: nếu quy tắc không có trong `RULES`, trả list một dòng `Quy tắc không hợp lệ: <quy tắc>`.
- B3: gọi `valid_drivers` để tách list hợp lệ và list thông báo.
- B4: xếp list hợp lệ theo quy tắc (một lượt cho thi đua, hai lượt cho danh bạ).
- B5: lấy `min(k, số tài xế)` dòng đầu (k nhỏ hơn hoặc bằng 0 thì không có dòng nào), định dạng `<hạng>. <mã> <tên> <điểm> điểm, <số chuyến> chuyến`.
- B6: nối các dòng thông báo `Bỏ qua ...` vào cuối và trả về.

Lưu đồ:

```
[Chuẩn hóa quy tắc] -> <Quy tắc hợp lệ?> -- không --> [Trả một dòng thông báo] -> [Kết thúc]
                              | có
                    [Tách hợp lệ / thông báo] -> [Xếp theo quy tắc]
                              -> [Lấy k dòng đầu, định dạng] -> [Nối các dòng Bỏ qua] -> [Kết thúc]
```

## 5. Bộ dữ liệu thử

Dữ liệu chung (thứ tự ban đầu): TX204 Minh 52 4.8, TX117 Khang 61 4.9, TX098 Hưng 61 4.9, TX309 Lan 70 4.7, TX221 Yến 40 4.5, TX150 Minh 52 4.8, TX999 Tâm 30 5.5.

| # | Bẫy | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả thật |
|---|---|---|---|---|
| 1 | 1 | `board(dữ liệu chung, "thi_dua", 4)` | TX098, TX117 (cùng 4.9, 61, mã nhỏ trước), TX150 trước TX204 (cùng 4.8, 52) dù TX204 đứng trước trong dữ liệu, rồi dòng `Bỏ qua TX999: điểm 5.5` | đúng như mong đợi |
| 2 | 2 | `rank_drivers(sáu tài xế hợp lệ, "danh_ba")` | `['TX221', 'TX150', 'TX204', 'TX309', 'TX117', 'TX098']` (hai Minh: TX150 rồi TX204) | đúng như mong đợi |
| 3 | 3 | `board([TX888 A -2 4.0, TX999 C 3 5.5, TX777 D -1 6, TX001 B 5 4.0], "thi_dua", 5)` | `1. TX001 B 4.0 điểm, 5 chuyến`, rồi `Bỏ qua TX888: số chuyến -2`, `Bỏ qua TX999: điểm 5.5`, `Bỏ qua TX777: điểm 6` (TX777 sai cả hai nhưng chỉ báo điểm) | đúng như mong đợi |
| 4 | 4 | `board(dữ liệu chung, " THI_DUA ", 1)` | `1. TX098 Hưng 4.9 điểm, 61 chuyến`, `Bỏ qua TX999: điểm 5.5` | đúng như mong đợi |
| 5 | 4 | `board(dữ liệu chung, "doanh thu", 3)` | `['Quy tắc không hợp lệ: doanh thu']` | đúng như mong đợi |
| 6 | 4 | `board(dữ liệu chung, "thi_dua", 0)` và `board(dữ liệu chung, "thi_dua", 99)` | k = 0: chỉ còn dòng `Bỏ qua TX999: điểm 5.5`; k = 99: đủ 6 dòng xếp hạng rồi dòng `Bỏ qua` | đúng như mong đợi |
| 7 | 5 | Gọi `board` và `rank_drivers` hai quy tắc trên dữ liệu chung, rồi so dữ liệu với bản chép trước đó | list tài xế không đổi | đúng như mong đợi |
| 8 | 5 | `rank_drivers` danh bạ cho 5.000 tài xế | đủ 5.000 mã, xong dưới 1 giây | đúng như mong đợi (khoảng vài chục mili giây) |

## 6. Độ phức tạp (n là số tài xế)

| Hàm | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| `rank_drivers` thi đua | O(n log n) | O(n) | Một lượt `sorted` (Timsort) tạo list mới |
| `rank_drivers` danh bạ | O(n log n) | O(n) | Hai lượt `sorted`, mỗi lượt O(n log n); hai lần cộng lại vẫn O(n log n) |
| `board` | O(n log n) | O(n) | Lọc bản ghi O(n), xếp O(n log n), lấy k dòng O(k) với k nhỏ hơn hoặc bằng n |
