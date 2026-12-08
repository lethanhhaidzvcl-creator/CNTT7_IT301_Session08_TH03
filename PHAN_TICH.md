# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem toàn bộ | Chọn 1, cách xem 1 | Danh sách và tổng số khách | Không có |
| Xem một trang | Vị trí bắt đầu | Tối đa 3 khách kèm vị trí | Vị trí không nguyên hoặc ngoài phạm vi |
| Khách đặt cọc | Mã khách | Thêm cuối, thông báo vị trí | Mã sai dạng hoặc trùng |
| Chèn khách ưu tiên | Mã, vị trí | Chèn vào vị trí chọn | Mã sai/trùng hoặc vị trí sai |
| Hủy suất | Vị trí | Xóa khách, thông báo mã/vị trí | Danh sách rỗng hoặc vị trí sai |
| Thoát | Chọn 5 | Thông báo kết thúc | Không có |

Mã được bỏ khoảng trắng đầu/cuối và chuyển chữ hoa; phải có dạng KH cùng 3 chữ số. Vị trí là số nguyên từ 1 đến giới hạn hiện tại. Menu sai in thông báo và tiếp tục.

## 2. Luồng chương trình

1. Tạo danh sách KH101 đến KH105 bằng `make_list()`.
2. In menu và nhận lựa chọn.
3. Xem danh sách: in toàn bộ hoặc nhập vị trí để xem trang 3 khách.
4. Đặt cọc: kiểm tra mã, thêm cuối bằng `add_last()`.
5. Chèn ưu tiên: kiểm tra mã trước, vị trí sau, gọi `insert_at()`.
6. Hủy suất: kiểm tra danh sách và vị trí, gọi `remove_at()`.
7. Thoát: in lời chào kết thúc.
8. Lỗi dữ liệu được thông báo, chương trình tiếp tục.

## 3. Sơ đồ con trỏ

### Chèn đầu
Trước: `head -> A -> B -> C -> None`, `tail -> C`  
Sau: `head -> X -> A -> B -> C -> None`, `tail -> C`  
Đặt `X.next = head`, cập nhật `head = X`. Nếu rỗng, `head` và `tail` cùng trỏ X.

### Chèn giữa
Trước: `A -> B -> C -> None`  
Chèn X sau B: `A -> B -> X -> C -> None`  
Đặt `X.next = previous.next`, sau đó `previous.next = X`. Không đổi head/tail.

### Chèn cuối n+1
Trước: `head -> A -> B -> C -> None`, `tail -> C`  
Sau: `head -> A -> B -> C -> X -> None`, `tail -> X`  
Đặt `tail.next = X`, cập nhật `tail = X`.

### Hủy cuối n
Trước: `head -> A -> B -> C -> None`, `tail -> C`  
Sau: `head -> A -> B -> None`, `tail -> B`  
Đặt `previous.next = None`, cập nhật `tail = previous`. Nếu node duy nhất bị xóa, head và tail đều None.

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua | Big-O |
|---|---|---|
| `count()` | n node | O(n) |
| `add_last()` | Không duyệt nhờ tail | O(1) |
| `get(k)` | Tối đa k+1 node | O(n) |
| `insert_at(k)` | Tối đa k node tìm node trước | O(n) |
| `remove_at(k)` | Tối đa k+1 node | O(n) |
| `page(start)` | start-1 node rồi tối đa 3 node | O(n) |

## 5. So với list Python

Chèn đầu linked list O(1), chỉ đổi head; list Python O(n) do dịch phần tử. Hủy đầu linked list O(1); list Python O(n) do dịch phần tử. Chèn/hủy giữa linked list cần duyệt đến node trước rồi đổi liên kết; list Python dịch các phần tử phía sau. Linked list thuận tiện khi chèn/hủy, nhưng truy cập theo chỉ số cần duyệt từ head.
