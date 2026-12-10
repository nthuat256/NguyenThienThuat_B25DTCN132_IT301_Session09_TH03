# PHÂN TÍCH – CellphoneS Pre-order CLI

## 1. Cấu trúc dữ liệu

Dùng danh sách liên kết đơn. Mỗi `Node` chứa mã khách trong `value` và con trỏ `next`. `head` trỏ node đầu, `tail` trỏ node cuối. Danh sách rỗng khi cả hai cùng bằng `None`. Không dùng list Python để lưu các node.

## 2. Input / Output và bẫy dữ liệu

| Chức năng | Input | Output / xử lý lỗi |
|---|---|---|
| Xem toàn bộ | Chọn 1 | In chuỗi từ `to_text()` và `Tổng: n khách`. |
| Xem một trang | Chọn 2, vị trí bắt đầu 1..n | In tối đa 3 cặp vị trí – mã. Trang cuối có thể chỉ còn 1 hoặc 2 khách. Vị trí sai báo `Vị trí phải là số nguyên` hoặc `Vị trí phải từ 1 đến n`. |
| Khách đặt cọc | Mã khách | Bỏ khoảng trắng hai đầu và viết hoa. Mã phải có dạng KH + 3 chữ số; mã trùng báo `Khách <mã> đã có trong danh sách`. Hợp lệ: thêm cuối, trả mã và vị trí n+1. |
| Chèn ưu tiên | Mã khách, vị trí 1..n+1 | Kiểm tra mã trước, vị trí sau. Thành công trả mã và vị trí. Sai mã hoặc vị trí báo ValueError tương ứng. |
| Hủy suất | Vị trí 1..n | Danh sách rỗng báo `Danh sách đặt cọc đang trống`. Vị trí sai báo lỗi số nguyên hoặc giới hạn. Thành công trả mã bị hủy và vị trí. |
| Thoát | Chọn 5 | In lời chào và kết thúc vòng lặp. |

Menu chính ngoài 1..5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Menu phụ ngoài 1 hoặc 2 in `Lựa chọn không hợp lệ.`. Lỗi dữ liệu ở một thao tác chỉ kết thúc thao tác đó, không kết thúc chương trình.

## 3. Luồng chương trình

1. Tạo danh sách mẫu KH101 đến KH105 bằng `make_list()`.
2. Lặp menu chính đến khi chọn 5.
3. Chọn xem: toàn bộ thì gọi `to_text()` và `count()`; xem trang thì gọi `page()`.
4. Chọn đặt cọc: kiểm tra mã, sau đó gọi `add_last()`.
5. Chọn chèn ưu tiên: kiểm tra mã trước, kiểm tra vị trí, sau đó gọi `insert_at()`.
6. Chọn hủy: kiểm tra danh sách rỗng, kiểm tra vị trí, sau đó gọi `remove_at()`.
7. Bắt lỗi `ValueError` tại menu để in thông báo và tiếp tục vòng lặp.

## 4. Sơ đồ con trỏ

Ký hiệu `A -> B` là `A.next = B`; `None` là không trỏ đến node nào.

### Chèn vị trí 1

Trước: `head -> A -> B`, `tail = B`.

Gán `X.next = A`, sau đó `head = X`.

Sau: `head -> X -> A -> B`, `tail = B`. Nếu danh sách rỗng, `X.next = None`, đồng thời `head = tail = X`.

### Chèn ở giữa

Trước: `head -> A -> B -> C`.

Tìm node trước vị trí chèn (A), gán `X.next = A.next` (B), rồi `A.next = X`.

Sau: `head -> A -> X -> B -> C`. `head` và `tail` không đổi.

### Chèn vị trí n+1

Trước: `head -> A -> B`, `tail = B`.

Gán `X.next = None`, `B.next = X`, rồi `tail = X`. `head` không đổi. Nếu danh sách rỗng thì xử lý như chèn vị trí 1.

### Hủy vị trí n

Trước: `head -> A -> B -> C`, `tail = C`.

Tìm node trước cuối (B), lưu C để trả mã, gán `B.next = None`, rồi `tail = B`. `head` không đổi. Nếu chỉ có một node, hủy nó sẽ đặt cả `head = None` và `tail = None`.

## 5. Số node duyệt và độ phức tạp

Với vị trí người dùng k (đếm từ 1):

- `get(k-1)`: đi qua k node để lấy node thứ k.
- `insert_at(k-1)`: chèn đầu đi 0 node; chèn vị trí k>1 cần đi qua k-1 node để tới node đứng trước vị trí chèn.
- `remove_at(k-1)`: xóa đầu đi 0 node; xóa vị trí k>1 cần đi qua k-1 node để tới node đứng trước node bị xóa.
- `page(start)`: đi qua start-1 node để tới vị trí bắt đầu, sau đó duyệt tối đa 3 node.

| Phương thức | Big-O | Ghi chú |
|---|---|---|
| `get` | O(n) | Duyệt từ head đến chỉ số cần lấy. |
| `insert_at` | O(n) | Tìm node trước vị trí chèn; chèn đầu O(1). |
| `remove_at` | O(n) | Tìm node trước vị trí xóa; xóa đầu O(1). |
| `page` | O(n) | Tìm vị trí bắt đầu, rồi lấy tối đa 3 node. |

Chèn ở vị trí 1 với danh sách liên kết đơn chỉ đổi `head` và `next`, không phải dịch chuyển node nên O(1). Với list Python, `insert(0, x)` phải dời các phần tử hiện có sang phải, nên O(n).
