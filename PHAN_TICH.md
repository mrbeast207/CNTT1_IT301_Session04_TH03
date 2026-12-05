# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

* Chức năng 1 (Kiểm tra mã vận đơn):
* Nhánh 1 nhập mã vận đơn `str`: đúng thì in `Mã <mã> hợp lệ.`, sai check digit thì in `Mã <mã> sai chữ số kiểm tra.`, sai dạng thì báo `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`.
* Nhánh 2 nhập 9 chữ số đầu `str`: đúng thì in `Mã đầy đủ: JT<10 chữ số>`, sai thì báo `Lỗi: Cần đúng 9 chữ số`.
* Chọn sai menu phụ: in `Lựa chọn không hợp lệ.`.


* Chức năng 2 (Nhận đơn):
* Nhập: mã vận đơn (`str`) và người nhận (`str`).
* Đúng: thêm vào cuối list và in `Đã nhận <MÃ> cho <Người nhận>. Có <n> đơn.`.
* Bẫy: sai dạng báo `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai check digit báo `Lỗi: Mã vận đơn sai chữ số kiểm tra`; trùng mã báo `Lỗi: Mã <MÃ> đã được nhận`; người nhận trống báo `Lỗi: Người nhận không được để trống`.


* Chức năng 3 (Kiểm tra lô mã):
* Nhập: chuỗi mã cách nhau dấu phẩy (`str`).
* Output: in `Hợp lệ <a>/<n> mã.`, có mã sai thì in thêm `Mã sai: ...` đúng thứ tự; lô rỗng thì in `Hợp lệ 0/0 mã.` và không in dòng mã sai.


* Chức năng 4 (Xem đơn đã nhận):
* Không cần nhập; in từng dòng `<stt>. <MÃ> | <Người nhận>` (hoặc báo chưa có đơn nếu rỗng).


* Chức năng 5 (Thoát & menu chính):
* Chọn `5`: in `Đã đóng ca nhận hàng. Tạm biệt!` và thoát.
* Nhập sai số menu chính: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.



## 2. Luồng chương trình

* Lấy list đơn mẫu từ `make_parcels()`, rồi lặp `while True` in menu và nhận lựa chọn `1-5`.
* Chọn `1`: chạy `check_menu()` để kiểm tra 1 mã hoặc tính chữ số kiểm tra từ 9 số đầu.
* Chọn `2`: gọi `receive(parcels, code_text, name)` trong `try/except ValueError`; lỗi thì in `Lỗi: <thông báo>` và giữ nguyên list.
* Chọn `3`: tách chuỗi theo dấu phẩy rồi gọi `invalid_codes(...)` để lọc mã sai, in số lượng hợp lệ và mã sai (nếu có).
* Chọn `4`: in list đơn đã nhận kèm số thứ tự.
* Chọn `5`: in lời chào và `break`; nhập sai thì báo lỗi rồi hỏi lại.

## 3. Ba hàm đệ quy

* `clean(text)`:
* Cơ sở: `text == ""` trả `""`.
* Bước đệ quy: bỏ khoảng trắng/gạch ngang ở `text[0]`, viết hoa chữ cái rồi nối với `clean(text[1:])`.
* Vì sao dừng: mỗi lần cắt 1 ký tự đầu nên chuỗi ngắn dần tới rỗng.


* `luhn_sum(digits, double)`:
* Cơ sở: `digits == ""` trả `0`.
* Bước đệ quy: tính điểm Luhn của `digits[0]` (tùy `double` và độ dài còn lại) cộng với `luhn_sum(digits[1:], double)`.
* Vì sao dừng: cắt `digits[1:]` sau mỗi lần gọi nên chuỗi sẽ hết.


* `invalid_codes(codes)`:
* Cơ sở: `codes` rỗng trả `[]`.
* Bước đệ quy: `strip()` phần tử đầu, kiểm tra hợp lệ rồi ghép với `invalid_codes(codes[1:])`.
* Vì sao dừng: mỗi bước bỏ 1 phần tử đầu của list nên chắc chắn hết.



Chạy tay `luhn_sum("8402193752", False)` (lấy `double` cho số cuối, đi từ trái qua):

* `'8'` (còn 10 số -> gấp đôi: `8*2=16 -> 7`) -> cộng `7`
* `'4'` (còn 9 số -> không gấp đôi) -> cộng `4`
* `'0'` (còn 8 số -> gấp đôi: `0`) -> cộng `0`
* `'2'` (còn 7 số -> không gấp đôi) -> cộng `2`
* `'1'` (còn 6 số -> gấp đôi: `2`) -> cộng `2`
* `'9'` (còn 5 số -> không gấp đôi) -> cộng `9`
* `'3'` (còn 4 số -> gấp đôi: `6`) -> cộng `6`
* `'7'` (còn 3 số -> không gấp đôi) -> cộng `7`
* `'5'` (còn 2 số -> gấp đôi: `5*2=10 -> 1`) -> cộng `1`
* `'2'` (còn 1 số -> không gấp đôi) -> cộng `2`
* `""` -> trả `0`, cộng ngược lên ra `40`.

