# Phân tích lỗi: Định dạng số tiền trên biên lai chuyển tiền MoMo

## 1. Phân tích Input / Output

### Hàm `format_money(amount)`

**Input:**
- `amount`: số nguyên (`int`) là số tiền cần định dạng.

**Output:**
- Chuỗi (`str`) chứa số tiền có dấu chấm ngăn cách hàng nghìn.

Trường hợp thường:
- `1234567` → `"1.234.567"`
- `45000` → `"45.000"`

Các trường hợp đặc biệt:
- `0`, `7`, `950` → giữ nguyên vì nhỏ hơn 1000.
- `1005` → `"1.005"` (nhóm sau phải đủ 3 chữ số).
- `-1500000` → `"-1.500.000"` (dấu âm ở đầu).

---

### Hàm `receipt_line(name, amount)`

**Input:**
- `name`: chuỗi (`str`) tên người nhận.
- `amount`: số nguyên (`int`) số tiền.

**Output:**
- Chuỗi biên lai dạng:

```
Chuyển tiền cho <tên>: <số tiền>đ
```

Trường hợp đặc biệt:
- Tên có khoảng trắng thừa:
  - `"  Nguyễn   Văn An "` → `"Nguyễn Văn An"`
- Tên rỗng:
  - `"   "` → `"Không rõ người nhận"`

---

## 2. Ba câu hỏi kiểm tra đệ quy

### Hàm `format_money(amount)`

**1. Trường hợp cơ sở là gì?**

Trường hợp cơ sở:

```python
amount < 1000
```

Vì số có ít hơn 4 chữ số không cần thêm dấu chấm.

Ví dụ:

```
950 → "950"
```

---

**2. Phần ghép từ kết quả nhỏ hơn ra sao?**

Một số tiền lớn được tách thành:

```
phần đầu = amount // 1000
ba chữ số cuối = amount % 1000
```

Kết quả:

```
format_money(amount // 1000)
+
"."
+
3 chữ số cuối
```

Ví dụ:

```
1005000

phần đầu: 1005
phần cuối: 000
```

Sau đó tiếp tục xử lý phần đầu.

---

**3. Mỗi lần gọi tiến về cơ sở thế nào?**

Mỗi lần đệ quy:

```python
amount // 1000
```

làm số chữ số giảm đi khoảng 3 chữ số.

Ví dụ:

```
1005000
↓
1005
↓
1
```

Cuối cùng đạt trường hợp `amount < 1000`.

---

## 3. Thiết kế giải pháp: chạy tay `format_money(1005000)`

Lời gọi:

```
format_money(1005000)
```

### Đi xuống:

Lần 1:

```
amount = 1005000

phần đầu = 1005000 // 1000 = 1005
ba số cuối = 1005000 % 1000 = 000
```

Gọi tiếp:

```
format_money(1005)
```

---

Lần 2:

```
amount = 1005

phần đầu = 1005 // 1000 = 1
ba số cuối = 1005 % 1000 = 005
```

Gọi tiếp:

```
format_money(1)
```

---

Lần 3:

```
amount = 1
```

Vì nhỏ hơn 1000 nên trả:

```
"1"
```

---

### Quay lên:

Tầng `1005`:

```
"1" + "." + "005"

= "1.005"
```

Tầng `1005000`:

```
"1.005" + "." + "000"

= "1.005.000"
```

---

Cách viết sai ra:

```
1.5.0
```

là do nhóm ba chữ số cuối không được giữ đủ 3 ký tự.

Ví dụ:

```
1005000 % 1000 = 5
```

Nếu nối trực tiếp:

```
1 + "." + 5 + "." + 0
```

sẽ thành:

```
1.5.0
```

Cần đảm bảo nhóm sau dấu chấm luôn đủ 3 chữ số:

```
005
000
```

---

## 4. Số âm nên xử lý ở đâu?

Nên xử lý **trước khi đệ quy**.

Ví dụ:

```
-1500000
```

Tách thành:

```
dấu = "-"
số cần xử lý = 1500000
```

Sau khi định dạng xong:

```
1.500.000
```

thêm dấu:

```
-1.500.000
```

Lý do:
- Đệ quy chỉ cần xử lý số dương.
- Không bị ảnh hưởng bởi dấu âm khi chia nhóm.

---

## 5. Số lời gọi đệ quy

Một số có `d` chữ số.

Mỗi lần chia cho 1000 làm giảm 3 chữ số.

Số lần gọi xấp xỉ:

```
d / 3
```

Không cần lo `RecursionError` vì số tiền thông thường chỉ có vài chục chữ số, độ sâu đệ quy rất nhỏ.

---

## 6. So sánh cách dùng `str(amount)` rồi chèn dấu chấm

Cách này không cần đệ quy.

Ví dụ:

```
str(1234567)
```

thành:

```
"1234567"
```

sau đó chèn dấu từ phải sang trái.

Ưu điểm:
- Dễ triển khai.
- Dễ kiểm soát chuỗi.

Nhược điểm:
- Không đúng yêu cầu bài vì yêu cầu sử dụng đệ quy.
- Phải xử lý vị trí chèn dấu thủ công.

Cách chia cho 1000 phù hợp hơn với yêu cầu vì tận dụng được tính chất nhóm 3 chữ số.

---

## 7. Bộ dữ liệu thử

| Input | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| 0 | "0" | "0" |
| 950 | "950" | "950" |
| 1000 | "1.000" | "1.000" |
| 1005 | "1.005" | "1.005" |
| 1000005 | "1.000.005" | "1.000.005" |
| -1500000 | "-1.500.000" | "-1.500.000" |
| 2500000000 | "2.500.000.000" | "2.500.000.000" |

---

## 8. Độ phức tạp

Gọi `d` là số chữ số của số tiền.

Mỗi lần đệ quy chia số cho 1000 và giảm khoảng 3 chữ số.

Do đó số lần gọi:

```
O(d)
```

Vì số chữ số:

```
d = log10(n)
```

nên nếu tính theo giá trị số tiền `n`:

```
O(log n)
```

Hai cách ghi đều đúng vì chúng chỉ khác cách biểu diễn kích thước đầu vào.