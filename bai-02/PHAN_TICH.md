# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ ghế | Không cần nhập | Hiển thị sơ đồ ghế và số ghế còn trống trên tổng số ghế. | Không có bẫy dữ liệu. |
| 2. Đặt ghế | Tên ghế (chuỗi), ví dụ `C5` | `Đã đặt ghế C5.` | Sai định dạng: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; ghế đã đặt: `Lỗi: Ghế C5 đã có người đặt`. |
| 3. Hủy ghế | Tên ghế (chuỗi), ví dụ `C5` | `Đã hủy ghế C5.` | Sai định dạng: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; ghế chưa đặt: `Lỗi: Ghế C5 chưa được đặt`. |
| 4. Tìm ghế ngồi cùng nhau | Số người k (số nguyên từ 1 đến 10) | `Gợi ý: A5 đến A7` (ví dụ tìm được 3 ghế liên tiếp). | Nếu k không phải số nguyên từ 1 đến 10: `Lỗi: Số người phải là số nguyên từ 1 đến 10`; nếu không tìm được: `Không còn đủ ghế liền nhau.` |
| 5. Thoát | Lựa chọn menu 5 | Kết thúc chương trình. | Menu không hợp lệ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Dữ liệu mẫu ban đầu:**

- Phòng chiếu có 5 hàng (A, B, C, D, E).
- Mỗi hàng có 10 ghế.
- Tổng số ghế: 50.
- Các ghế đã đặt: A3, A4, C5, C6, C7, E1.
- Số ghế còn trống: 44.

## 2. Luồng chương trình

**Bước 1: Khởi tạo chương trình**

- Tạo phòng chiếu bằng hàm `make_sample_hall()`.
- Mỗi hàng là một list riêng biệt để tránh lỗi dùng chung vùng nhớ.
- Các ghế trống được biểu diễn bằng `"."`, ghế đã đặt được biểu diễn bằng `"X"`.

**Bước 2: Hiển thị menu**

- In menu gồm 5 chức năng.
- Nhận lựa chọn từ người dùng.

**Bước 3: Xử lý lựa chọn**

- Nếu chọn 1: Gọi hàm `render()` để hiển thị sơ đồ và gọi `free_count()` để đếm ghế trống.
- Nếu chọn 2: Nhập tên ghế, kiểm tra bằng `parse_seat()`, sau đó gọi `book()` để đặt ghế.
- Nếu chọn 3: Nhập tên ghế, kiểm tra bằng `parse_seat()`, sau đó gọi `cancel()` để hủy ghế.
- Nếu chọn 4: Nhập số người k, kiểm tra k nằm trong khoảng 1–10, sau đó gọi `find_block()` để tìm khối ghế trống liên tiếp đầu tiên.
- Nếu chọn 5: Thông báo thoát và kết thúc vòng lặp.
- Nếu nhập lựa chọn khác: In thông báo lựa chọn không hợp lệ.

**Bước 4: Xử lý lỗi**

- Nếu dữ liệu không hợp lệ, chương trình hiển thị thông báo lỗi tương ứng.
- Không làm thay đổi sơ đồ ghế khi thao tác thất bại.
- Sau khi xử lý xong, chương trình quay lại menu chính để người dùng tiếp tục thao tác.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

### 3.1. Cách tạo sai: các hàng dùng chung vùng nhớ

Đoạn code:

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall
 |
 +----> [row_1, row_1]
             |
             v
          [".", ".", "."]
```

Hai phần tử `hall[0]` và `hall[1]` cùng tham chiếu đến một list.

Kiểm chứng:

```python
print(hall[0] is hall[1])
```

Kết quả:

```text
True
```

Khi đặt ghế ở hàng đầu tiên:

```python
hall[0][1] = "X"
```

Kết quả:

```text
Xét hàng A: . X .
Xét hàng B: . X .
```

Cả hai hàng đều thay đổi vì chúng dùng chung một vùng nhớ.

### 3.2. Cách tạo đúng: mỗi hàng có một list riêng

Đoạn code:

```python
hall = []

for i in range(2):
    row = ["."] * 3
    hall.append(row)
```

Sơ đồ tham chiếu:

```text
hall
 |
 +----> [row_1, row_2]
          |       |
          v       v
       [".", ".", "."]   [".", ".", "."]
```

Hai hàng tham chiếu đến hai list khác nhau.

Kiểm chứng:

```python
print(hall[0] is hall[1])
```

Kết quả:

```text
False
```

Khi đặt ghế ở hàng đầu tiên:

```python
hall[0][1] = "X"
```

Kết quả:

```text
Hàng A: . X .
Hàng B: . . .
```

Chỉ hàng A thay đổi, hàng B được giữ nguyên.

**Kết luận:** Phải tạo từng hàng bằng một list mới để các hàng không dùng chung vùng nhớ.

## 4. Công thức chỉ số và Big-O

### 4.1. Công thức chuyển tên ghế thành chỉ số

Với tên ghế có dạng chữ cái hàng và số ghế, ví dụ `C5`:

- Chỉ số hàng: `ord("C") - ord("A") = 2`.
- Chỉ số ghế: `int("5") - 1 = 4`.

Công thức tổng quát:

```python
row_index = ord(seat[0]) - ord("A")
col_index = int(seat[1:]) - 1
```

Truy cập ghế:

```python
hall[row_index][col_index]
```

Ví dụ `C5` tương ứng với `hall[2][4]`.

### 4.2. Bảng độ phức tạp

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Tạo phòng chiếu | O(R × C) | Tạo R hàng, mỗi hàng có C ghế. |
| Đặt ghế | O(1) | Truy cập trực tiếp bằng chỉ số hàng và ghế. |
| Hủy ghế | O(1) | Truy cập trực tiếp bằng chỉ số hàng và ghế. |
| Đếm ghế trống | O(R × C) | Duyệt toàn bộ R hàng và C ghế mỗi hàng. |
| Tìm khối ghế | O(R × C) | Trong trường hợp xấu nhất phải duyệt toàn bộ sơ đồ ghế. |

**Kết luận:**

- Truy cập, đặt và hủy ghế có độ phức tạp O(1) vì sử dụng chỉ số.
- Đếm ghế trống và tìm khối ghế có độ phức tạp O(R × C) vì cần duyệt qua các ghế trong phòng.
- Với phòng chiếu có 5 hàng và 10 ghế mỗi hàng, tổng số vị trí cần xét tối đa là 50.