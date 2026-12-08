# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | không có | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng: `Lộ trình đang rỗng.` |
| 2. Chèn điểm dừng | vị trí (str đổi sang int), tên (str) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Vị trí ngoài 1..n+1: `Lỗi: Vị trí phải từ 1 đến <n+1>`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; tên trống hoặc quá 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự`. Chèn ở cuối dịch 0 điểm, ở đầu dịch n điểm |
| 3. Xóa điểm dừng | vị trí (int) | `Đã xóa <tên> (dịch <k> điểm).` | Ngoài 1..n: `Lỗi: Vị trí phải từ 1 đến <n>`; lộ trình rỗng: `Lỗi: Vị trí phải từ 1 đến 0`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Xóa điểm cuối dịch 0 điểm |
| 4. Sắp lại lộ trình | menu phụ `1` hoặc `2`; với `2` thêm k (int) | `Đã đảo ngược (<s> lần đổi chỗ).` / `Đã xoay (<s> lần đổi chỗ).` | k ngoài 1..n: `Lỗi: Vị trí phải từ 1 đến <n>`; k không phải số: `Lỗi: Vị trí phải là số nguyên`; menu phụ sai: `Lựa chọn không hợp lệ.`. k = 1 giữ nguyên, k = n đưa điểm cuối lên đầu |
| 5. Thoát | không có | `Chúc tài xế giao hàng thuận lợi!` | Không có |
| Menu chính | lựa chọn (str) | chạy chức năng tương ứng | Ngoài 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Mọi lỗi chỉ in ra rồi quay lại menu chính, chương trình không dừng.

## 2. Luồng chương trình

```
route = make_route()
lặp mãi:
    in menu chính; đọc lựa chọn
    "1": in các điểm theo dạng "<số>. <tên>" nối bằng " -> "
    "2": đọc vị trí (read_pos), đọc tên; insert_stop; in số điểm đã dịch
    "3": đọc vị trí; remove_stop; in tên điểm đã xóa và số điểm đã dịch
    "4": in menu phụ; "1" gọi reverse_route; "2" đọc k rồi gọi rotate_route; in số lần đổi chỗ
    "5": in lời chào, thoát vòng lặp
    ngược lại: báo lựa chọn không hợp lệ
    mọi ValueError trong 2, 3, 4: in "Lỗi: <thông báo>"

insert_stop(route, pos, name):
    kiểm tra pos trong 1..n+1 và tên hợp lệ
    thêm một ô ở cuối list
    với idx từ n về pos (đi lùi): route[idx] = route[idx - 1]  (đếm một lần dịch)
    route[pos - 1] = tên

remove_stop(route, pos):
    kiểm tra pos trong 1..n; lưu tên
    với idx từ pos - 1 đến n - 2 (đi tiến): route[idx] = route[idx + 1]  (đếm một lần dịch)
    pop() ô cuối

reverse_range(route, i, j):
    khi i < j: đổi chỗ route[i], route[j]; i tăng, j giảm; đếm một lần đổi chỗ
```

Các hàm nghiệp vụ không gọi `input()` hay `print()`.

## 3. Số điểm phải dịch

Với n điểm trước khi thao tác (chèn ở vị trí p dịch n − p + 1 điểm, xóa ở vị trí p dịch n − p điểm):

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n | n − p + 1 (p ≈ n/2 thì khoảng n/2) | 0 | O(n) trường hợp xấu và trung bình; O(1) khi chèn cuối |
| Xóa | n − 1 | n − p (khoảng n/2) | 0 | O(n) trường hợp xấu và trung bình; O(1) khi xóa cuối |

Ví dụ n = 5: chèn vị trí 2 dịch 4 điểm; chèn vị trí 6 (cuối) dịch 0; xóa vị trí 3 dịch 2; xóa vị trí 5 (cuối) dịch 0.

Chiều dịch: khi chèn phải dịch **từ cuối về vị trí chèn**, mỗi điểm chép sang ô bên phải đã trống hoặc đã được chép đi; đi từ trước ra sau sẽ ghi đè lên điểm chưa kịp dịch và mất điểm dừng. Khi xóa phải dịch **từ trước ra sau** vì mỗi điểm chép sang ô bên trái vừa được giải phóng.

## 4. Xoay bằng ba lần đảo

Chạy tay với 5 điểm mẫu và k = 3 (đặt A = Kho Quận 1, B = Chợ Bến Thành, C = Nhà thờ Đức Bà, D = Landmark 81, E = Thảo Điền):

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | A B C D E |
| Đảo đoạn đầu (k − 1 = 2 điểm: chỉ số 0..1) | B A C D E |
| Đảo đoạn sau (3 điểm: chỉ số 2..4) | B A E D C |
| Đảo cả list | C D E A B |

Kết quả: Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành, bắt đầu từ điểm thứ 3 và các điểm trước đó xuống cuối, giữ nguyên thứ tự.

**Vì sao đúng:** gọi X là k − 1 điểm đầu, Y là phần còn lại, cần có Y X. Đảo từng đoạn cho X^R Y^R; đảo cả list đảo ngược thứ tự ghép và đảo lại từng đoạn: (X^R Y^R)^R = (Y^R)^R (X^R)^R = Y X.

**Số lần đổi chỗ:** ba lần đảo lần lượt đổi ⌊(k − 1)/2⌋, ⌊(n − k + 1)/2⌋ và ⌊n/2⌋ lần, tổng xấp xỉ n (đúng bằng n trong ví dụ n = 200.000, k = 100.001; với n = 5, k = 3 là 1 + 1 + 2 = 4 lần), nên là O(n). Với n = 6, k = 3 là 1 + 2 + 3 = 6 lần, khớp thông báo mẫu `Đã xoay (6 lần đổi chỗ).`

**Bộ nhớ phụ:** chỉ vài biến (hai chỉ số, bộ đếm), tức O(1). Cách cắt lát `route[k-1:] + route[:k-1]` tạo hai list con rồi một list mới, tốn O(n) bộ nhớ phụ, và với lộ trình hàng trăm nghìn điểm còn phải gán lại list; cách ba lần đảo làm tại chỗ nên không có chi phí đó.
