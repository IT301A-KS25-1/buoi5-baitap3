# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra mã vận đơn | Mã vận đơn (str), hoặc 9 chữ số đầu (str) | `Mã JT8402193752 hợp lệ.` hoặc `Mã đầy đủ: JT2604559019` | `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; `Lỗi: Mã vận đơn sai chữ số kiểm tra`; `Lỗi: Cần đúng 9 chữ số`; lựa chọn sai: `Lựa chọn không hợp lệ.` |
| 2. Nhận đơn | Mã vận đơn (str), tên người nhận (str) | `Đã nhận JT2604559019 cho Phạm Minh Thư. Có 4 đơn.` | Mã sai định dạng; `Lỗi: Mã vận đơn sai chữ số kiểm tra`; `Lỗi: Mã JT... đã được nhận`; `Lỗi: Người nhận không được để trống` |
| 3. Kiểm tra lô mã đối tác | Danh sách mã vận đơn, ngăn cách bằng dấu phẩy (str) | `Hợp lệ 2/3 mã.` | In thêm `Mã sai: ...` nếu có mã không hợp lệ |
| 4. Xem đơn đã nhận | Không có dữ liệu nhập | Hiển thị danh sách mã và tên người nhận, ví dụ: `4. JT2604559019 | Phạm Minh Thư` | Nếu danh sách rỗng: `Chưa có đơn hàng nào.` |
| 5. Thoát | Lựa chọn (str) | `Đã đóng ca nhận hàng. Tạm biệt!` | Nếu chọn ngoài 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Chương trình gọi `make_parcels()` để tạo danh sách các đơn hàng mẫu ban đầu.
2. Hiển thị menu chính và nhận lựa chọn của người dùng.
3. Nếu chọn chức năng 1:
   - Chọn kiểm tra mã: gọi `normalize()` để làm sạch và kiểm tra định dạng, sau đó gọi `is_valid()` để kiểm tra chữ số Luhn.
   - Chọn tính chữ số kiểm tra: nhập 9 chữ số đầu, gọi `check_digit()` để tính chữ số cuối.
4. Nếu chọn chức năng 2:
   - Nhập mã vận đơn và tên người nhận.
   - Gọi `receive()` để kiểm tra mã, kiểm tra trùng lặp và tên người nhận.
   - Nếu hợp lệ, thêm đơn vào danh sách và thông báo số đơn hiện có.
5. Nếu chọn chức năng 3:
   - Nhập nhiều mã, tách thành danh sách bằng dấu phẩy.
   - Gọi `invalid_codes()` để lọc các mã sai.
   - Tính số mã hợp lệ và hiển thị danh sách mã sai nếu có.
6. Nếu chọn chức năng 4: hiển thị danh sách đơn hàng đã nhận.
7. Nếu chọn chức năng 5: in thông báo đóng ca và kết thúc chương trình.
8. Nếu lựa chọn không hợp lệ: thông báo lỗi và quay lại menu chính.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean` | `text == ""`, trả về chuỗi rỗng | Xử lý ký tự đầu tiên rồi gọi `clean(text[1:])` với phần chuỗi còn lại | Mỗi lần gọi bỏ đi 1 ký tự, cuối cùng chuỗi rỗng |
| `luhn_sum` | `digits == ""`, trả về 0 | Lấy chữ số cuối, xử lý gấp đôi nếu cần rồi gọi `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi bỏ đi 1 chữ số, cuối cùng không còn chữ số |
| `invalid_codes` | `codes == []`, trả về danh sách rỗng | Kiểm tra mã đầu tiên rồi gọi `invalid_codes(codes[1:])` với danh sách còn lại | Mỗi lần gọi bỏ đi 1 mã, cuối cùng danh sách rỗng |

### Chạy tay `luhn_sum("8402193752", False)`

Hàm xử lý từ phải sang trái. `False` nghĩa là chữ số cuối cùng không được gấp đôi. Nếu gấp đôi ra số lớn hơn 9 thì trừ 9.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có: 5 × 2 = 10, trừ 9 | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có: 3 × 2 | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có: 1 × 2 | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có: 0 × 2 | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có: 8 × 2 = 16, trừ 9 | 7 |
| **Tổng** | | | **40** |

Kết luận:

- Tổng Luhn = 40.
- 40 chia hết cho 10 nên mã `JT8402193752` có chữ số kiểm tra hợp lệ.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Trong Python, chuỗi là kiểu dữ liệu không thể thay đổi trực tiếp. Khi thực hiện `text[1:]`, Python tạo một chuỗi mới chứa các ký tự còn lại.

Ví dụ với chuỗi có độ dài `n`:

- Lần gọi thứ nhất: chép khoảng `n - 1` ký tự.
- Lần gọi thứ hai: chép khoảng `n - 2` ký tự.
- Các lần tiếp theo tiếp tục giảm dần.
- Tổng số ký tự phải chép xấp xỉ:

\[
(n-1)+(n-2)+...+1
\]

\[
= \frac{n(n-1)}{2}
\]

Vì vậy:

- Mỗi lần cắt chuỗi có chi phí phụ thuộc vào độ dài chuỗi còn lại.
- Tổng chi phí chép chuỗi của cách đệ quy dùng `text[1:]` là \(O(n^2)\).
- Độ sâu đệ quy là \(O(n)\), vì mỗi lần gọi xử lý một ký tự.

**Kết luận:** Cách viết đệ quy giúp chương trình dễ thể hiện quy luật xử lý từng ký tự, nhưng việc cắt chuỗi liên tục làm tăng chi phí thời gian và bộ nhớ tạm khi chuỗi đầu vào dài.