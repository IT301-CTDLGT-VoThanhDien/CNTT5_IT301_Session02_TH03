# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Lựa chọn `1`, `2` hoặc `3`. Với `2` và `3`, nhập thêm `k` là số nguyên dương. | `1` in toàn bộ và dòng `Tổng: <n> hành khách`. `2` in `k` người đầu. `3` in `k` người cuối theo thứ tự mã tăng dần. Nếu `k > n`, in tất cả. Mỗi lượt xem đánh số dòng từ 1. | `Lỗi: Số hành khách phải là số nguyên dương` nếu `k` không hợp lệ. |
| 2. Check-in | Mã đặt chỗ và họ tên là chuỗi. Hành lý là số nguyên từ 0 đến 40 kg. | Chèn hành khách theo thứ tự mã và in `Đã check-in <mã> ở vị trí <i>/<n>.`, với `i` đếm từ 1 và `n` là số hành khách sau khi chèn. Mã nhỏ nhất vào vị trí 1. Mã lớn nhất vào vị trí cuối. | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` nếu sai định dạng. `Lỗi: Mã đặt chỗ <MÃ> đã check-in` nếu trùng mã. `Lỗi: Họ tên không được để trống` nếu tên rỗng sau khi bỏ khoảng trắng hai đầu. `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` nếu hành lý không hợp lệ. Danh sách giữ nguyên trong cả bốn trường hợp. |
| 3. Tra cứu | Lựa chọn `1` để tìm tuần tự, `2` để tìm có dừng sớm. Nhập thêm mã đặt chỗ. | In tên cách tìm, thông tin hành khách hoặc `không có <mã>`, và số mã đã xét. | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` nếu mã sai định dạng. |
| 4. Thống kê hành lý | Danh sách hành khách hiện tại. | `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số> hành khách.` Dữ liệu mẫu cho 97 kg và 2 hành khách vượt 20 kg. Danh sách rỗng cho hai kết quả bằng 0. | — |
| 5. Thoát | Chọn `5` ở menu chính. | `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` rồi kết thúc chương trình. | — |
| Menu chính và menu phụ | Nhập lựa chọn theo các số trên menu. | Mở chức năng hoặc thực hiện cách xem, cách tìm đã chọn. | Menu phụ in `Lựa chọn không hợp lệ.` Menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Chương trình hiện lại menu chính. |

Khi check-in hoặc tra cứu, chương trình bỏ khoảng trắng hai đầu mã, chấp nhận hai chữ cái `A–Z` hoặc `a–z` theo sau bởi ba chữ số `0–9`, rồi chuyển mã thành chữ in hoa. Ví dụ, ` dn452 ` thành `DN452`, còn `A1234` và `AB12` báo lỗi định dạng.

## 2. Luồng chương trình

1. Gọi `make_passengers()` một lần để lấy bản sao danh sách mẫu đã xếp tăng dần. Giữ danh sách này trong suốt phiên chạy.
2. In menu chính và đọc lựa chọn. Khi chọn xem hoặc tra cứu, in menu phụ rồi đọc các trường cần cho cách đã chọn. Khi chọn check-in, đọc mã, họ tên và hành lý. Khi chọn thống kê, duyệt danh sách hiện tại.
3. Gọi hàm nghiệp vụ tương ứng và in kết quả. Với dữ liệu sai, in thông báo lỗi rồi quay về menu chính. Riêng check-in chỉ chèn phần tử sau khi kiểm tra xong mọi trường.
4. In lại menu sau mỗi thao tác. Khi người dùng chọn `5` hoặc luồng nhập kết thúc, in lời chào và thoát.

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm | Số lần xét tiết kiệm | Lý do dừng sớm hoặc kết thúc |
|---|---:|---:|---:|---|
| `DN452` | 4 | 4 | 0 | Cả hai gặp mã cần tìm ở vị trí 4. |
| `CA000` | 6 | 3 | 3 | `CK310` ở vị trí 3 đã lớn hơn `CA000`. |
| `AA000` | 6 | 1 | 5 | `AB123` ở vị trí 1 đã lớn hơn `AA000`. |
| `ZZ999` | 6 | 6 | 0 | Mọi mã trong danh sách đều nhỏ hơn `ZZ999`. |

Mỗi hành khách được xét tính là một lần so sánh mã. Tìm có dừng sớm tiết kiệm bước khi mã cần tìm vắng mặt và gặp mã lớn hơn trước phần tử cuối. Hai cách xét cùng số phần tử khi tìm thấy mã, khi mã cần tìm lớn hơn mã cuối, hoặc khi mã lớn hơn đầu tiên nằm ở cuối danh sách. Với `n` hành khách, cả hai có thời gian xấu nhất O(n) vì có thể phải xét đủ `n` phần tử, và dùng bộ nhớ phụ O(1).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- **Tìm vị trí chèn.** Duyệt từ đầu để phát hiện mã trùng hoặc tìm phần tử đầu tiên có mã lớn hơn. Nếu mã được chèn vào vị trí `i` tính từ 1 và `i ≤ n`, vòng lặp xét `i` phần tử. Nếu chèn cuối tại `i = n + 1`, vòng lặp xét `n` phần tử. Chi phí tìm vị trí xấu nhất là O(n).
- **Chèn vào list.** Với `n` hành khách trước khi chèn, có `n - i + 1` phần tử phía sau vị trí `i` cần dịch sang phải. Chèn đầu dịch `n` phần tử. Chèn cuối không dịch phần tử nào, dù Python đôi khi cần cấp phát lại vùng lưu trữ. Tìm vị trí rồi chèn có tổng thời gian xấu nhất O(n).
- **Thống kê hành lý.** Duyệt danh sách một lần, cộng số kg vào biến tổng và tăng biến đếm khi hành lý vượt 20 kg. Thời gian là O(n). Số biến giữ giá trị trung gian cố định và không tạo list phụ, nên bộ nhớ phụ là O(1).
