# PHÂN TÍCH – FPT Shop Accessory Match CLI

## 1. Phân tích Input/Output

Danh mục `catalog` là list các tuple `(giá, mã, tên)`. Danh mục luôn được xếp tăng dần theo khóa `(giá, mã)`. Giá là số nguyên VND. Một cặp chỉ gồm hai phần tử ở hai vị trí khác nhau.

| Hàm/chức năng | Input | Output và trường hợp đặc biệt |
|---|---|---|
| `make_catalog()` | Không có | Trả về 8 phụ kiện mẫu theo thứ tự `(giá, mã, tên)`, đã xếp theo giá rồi mã. |
| `check_amount(value)` | Chuỗi hoặc số nguyên biểu diễn số tiền | Trả về số nguyên từ 1.000 đến 50.000.000. Chuỗi có thể có dấu chấm phân tách hàng nghìn. Dữ liệu sai hoặc ngoài giới hạn phát sinh `ValueError` với thông báo đúng đề. |
| `exact_pair(catalog, budget)` | Danh mục đã xếp và ngân sách nguyên | Trả về `(pair, steps)`. `pair` là hai tuple phụ kiện có tổng đúng ngân sách; `steps` là số lần tính tổng. Nếu không có cặp, trả `(None, steps)`. Danh mục rỗng hoặc chỉ có một món trả `(None, 0)`. |
| `closest_pair(catalog, budget)` | Danh mục đã xếp và ngân sách nguyên | Trả về `(pair, remainder)`, trong đó tổng giá của `pair` là tổng lớn nhất không vượt ngân sách và `remainder = budget - tổng`. Nếu danh mục rỗng, có dưới hai món hoặc ngân sách nhỏ hơn tổng hai món rẻ nhất thì trả `(None, None)`. |
| `add_accessory(catalog, price, code, name)` | Danh mục, giá, mã `FS` + 3 chữ số, tên 1–40 ký tự | Chuẩn hóa mã thành chữ hoa, kiểm tra hợp lệ và trùng mã, chèn theo khóa `(giá, mã)`, cập nhật list tại chỗ và trả vị trí từ 1. Nếu dữ liệu sai, phát sinh `ValueError` và danh mục không thay đổi. |
| Chức năng 1 – Xem danh mục | Không có | In từng phụ kiện theo vị trí từ 1 và dòng `Có <n> phụ kiện`. |
| Chức năng 2 – Ghép đúng | Ngân sách | In cặp có tổng đúng và số bước; nếu không tìm thấy, in `không có hai món nào vừa đúng` cùng số bước. |
| Chức năng 3 – Ghép sát nhất | Ngân sách | In cặp có tổng lớn nhất không vượt ngân sách và số tiền còn dư; nếu không đủ mua hai món, in thông báo tương ứng. |
| Chức năng 4 – Thêm phụ kiện | Giá, mã, tên | Chèn đúng vị trí và in vị trí từ 1. Giá, mã trùng, mã sai hoặc tên sai đều báo lỗi; không thêm dữ liệu sai. |
| Chức năng 5 – Thoát | Không có | In tổng số phụ kiện hiện tại rồi kết thúc. |

## 2. Luồng chương trình và quy trình giải quyết

### 2.1. Luồng chương trình

1. Gọi `make_catalog()` để nạp danh mục mẫu đã được xếp theo `(giá, mã)`.
2. Hiển thị menu chính và nhận lựa chọn.
3. Nếu xem danh mục, duyệt list theo thứ tự hiện tại và in số lượng.
4. Nếu ghép đúng hoặc ghép sát, kiểm tra ngân sách rồi gọi hàm hai con trỏ tương ứng.
5. Nếu thêm phụ kiện, đọc đủ ba trường, kiểm tra dữ liệu, tìm vị trí chèn theo `(giá, mã)` và chèn vào list.
6. Nếu thoát, in số phụ kiện hiện có và kết thúc. Lựa chọn hoặc dữ liệu không hợp lệ chỉ báo lỗi, không làm chương trình dừng bất thường.

### 2.2. Áp dụng kỹ thuật hai con trỏ

Bản vét cạn xét tất cả cặp `(i, j)` với `i < j`. Với mỗi cặp, chương trình tính `catalog[i][0] + catalog[j][0]` rồi so với ngân sách. Cách này không tận dụng việc danh mục đã xếp.

Hai con trỏ tận dụng thứ tự tăng dần:

- `lo` bắt đầu ở đầu danh mục, là món rẻ nhất còn xét.
- `hi` bắt đầu ở cuối danh mục, là món đắt nhất còn xét.
- Nếu tổng nhỏ hơn ngân sách, tăng `lo` để thử món rẻ phía trái tiếp theo.
- Nếu tổng lớn hơn ngân sách, giảm `hi` để thử món rẻ hơn ở phía phải.
- Dừng khi `lo >= hi`, vì không còn hai món khác nhau.

Mỗi bước loại bỏ ít nhất một đầu của đoạn đang xét, do đó số bước tối đa là `n - 1`.

## 3. Giải thuật `exact_pair`

### 3.1. Các bước

- **B1:** Đặt `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- **B2:** Khi `lo < hi`, tính `total = catalog[lo][0] + catalog[hi][0]` và tăng `steps` lên 1.
- **B3:** Nếu `total == budget`, trả về hai phụ kiện ở `lo`, `hi` và số bước.
- **B4:** Nếu `total < budget`, tăng `lo` lên 1 vì cần tổng lớn hơn.
- **B5:** Nếu `total > budget`, giảm `hi` đi 1 vì cần tổng nhỏ hơn.
- **B6:** Khi `lo >= hi`, trả `(None, steps)` vì không còn cặp hai món khác nhau.

### 3.2. Lưu đồ

```text
Bắt đầu
   |
lo = 0, hi = n - 1, steps = 0
   |
lo < hi ? -------- Không ------> Trả (None, steps)
   |
  Có
   |
Tính giá[lo] + giá[hi]; steps += 1
   |
Tổng == ngân sách ? -- Có -----> Trả (cặp, steps)
   |
 Không
   |
Tổng < ngân sách ? ---- Có ----> lo += 1
   |                              |
 Không                            |
   |                              |
hi -= 1                           |
   |                              |
   +----------- quay lại --------+
```

### 3.3. Chạy tay với ngân sách 800.000đ

Danh mục mẫu có giá theo vị trí từ 0: `90.000, 150.000, 250.000, 250.000, 390.000, 490.000, 650.000, 890.000`.

| Bước | `lo` | `hi` | Hai món đang xét | Tổng | So với 800.000đ | Di chuyển |
|---:|---:|---:|---|---:|---|---|
| 1 | 0 | 7 | FS204 + FS205 | 980.000đ | Lớn hơn | Giảm `hi` còn 6 |
| 2 | 0 | 6 | FS204 + FS202 | 740.000đ | Nhỏ hơn | Tăng `lo` lên 1 |
| 3 | 1 | 6 | FS201 + FS202 | 800.000đ | Bằng | Tìm thấy cặp, dừng |

Kết quả: `FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ)`, **3 bước**.

### 3.4. Chạy tay với ngân sách 180.000đ

| Bước | `lo` | `hi` | Hai món đang xét | Tổng | So với 180.000đ | Di chuyển |
|---:|---:|---:|---|---:|---|---|
| 1 | 0 | 7 | FS204 + FS205 | 980.000đ | Lớn hơn | `hi` thành 6 |
| 2 | 0 | 6 | FS204 + FS202 | 740.000đ | Lớn hơn | `hi` thành 5 |
| 3 | 0 | 5 | FS204 + FS206 | 580.000đ | Lớn hơn | `hi` thành 4 |
| 4 | 0 | 4 | FS204 + FS203 | 480.000đ | Lớn hơn | `hi` thành 3 |
| 5 | 0 | 3 | FS204 + FS209 | 340.000đ | Lớn hơn | `hi` thành 2 |
| 6 | 0 | 2 | FS204 + FS207 | 340.000đ | Lớn hơn | `hi` thành 1 |
| 7 | 0 | 1 | FS204 + FS201 | 240.000đ | Lớn hơn | `hi` thành 0, dừng |

Kết quả: không có cặp vừa đúng, **7 bước**. Hai con trỏ không bao giờ ghép FS204 với chính nó vì vòng lặp chỉ chạy khi `lo < hi`.

## 4. Vì sao được phép dịch con trỏ

Điều kiện quan trọng là danh mục phải được xếp tăng dần theo giá.

- **Nếu tổng nhỏ hơn ngân sách:** với món ở `lo` cố định, mọi món bên phải `hi` đang xét đều có giá không lớn hơn món tại `hi`. Vì vậy ghép món `lo` với một món bên phải hơn nữa cũng không thể đạt tổng lớn hơn ngân sách. Có thể bỏ hẳn món tại `lo` và tăng `lo`.
- **Nếu tổng lớn hơn ngân sách:** với món ở `hi` cố định, mọi món bên trái `lo` đều có giá không nhỏ hơn món tại `lo`. Ghép chúng với món `hi` sẽ cho tổng ít nhất bằng tổng đang xét, vẫn quá ngân sách. Có thể bỏ hẳn món tại `hi` và giảm `hi`.

Nếu danh mục không được xếp tăng dần, hai kết luận trên không còn đúng và thuật toán có thể bỏ qua đáp án hợp lệ. Vì vậy sau khi thêm phụ kiện phải chèn đúng vị trí, không được nối tùy ý vào cuối list.

## 5. Thiết kế `closest_pair` và chạy tay ngân sách 1.000.000đ

`closest_pair` cũng dùng `lo`, `hi` và một vòng `while`:

1. Khởi tạo `best_pair = None`, `best_total = None`.
2. Tính tổng hai đầu.
3. Nếu tổng không vượt ngân sách và lớn hơn `best_total`, lưu cặp hiện tại thành kỷ lục mới.
4. Nếu tổng bằng ngân sách, đây là mức tốt nhất có thể nên trả ngay.
5. Nếu tổng nhỏ hơn ngân sách, tăng `lo` để tìm tổng lớn hơn.
6. Nếu tổng lớn hơn ngân sách, giảm `hi` để tổng giảm.
7. Kết thúc, trả cặp tốt nhất và phần dư. Nếu chưa từng có tổng hợp lệ thì không đủ mua hai món.

| Bước | `lo` | `hi` | Hai món đang xét | Tổng | Xử lý |
|---:|---:|---:|---|---:|---|
| 1 | 0 | 7 | FS204 + FS205 | 980.000đ | Lập kỷ lục 980.000đ; tăng `lo` |
| 2 | 1 | 7 | FS201 + FS205 | 1.040.000đ | Vượt ngân sách; giảm `hi` |
| 3 | 1 | 6 | FS201 + FS202 | 800.000đ | Không phá kỷ lục; tăng `lo` |
| 4 | 2 | 6 | FS207 + FS202 | 900.000đ | Không phá kỷ lục; tăng `lo` |
| 5 | 3 | 6 | FS209 + FS202 | 900.000đ | Không phá kỷ lục; tăng `lo` |
| 6 | 4 | 6 | FS203 + FS202 | 1.040.000đ | Vượt ngân sách; giảm `hi` |
| 7 | 4 | 5 | FS203 + FS206 | 880.000đ | Không phá kỷ lục; tăng `lo`, dừng |

Kỷ lục lớn nhất không vượt ngân sách là **980.000đ**, gồm FS204 và FS205. Phần dư là **20.000đ**.

## 6. Bộ dữ liệu kiểm thử và kết quả chạy thật

| Trường hợp | Input | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| Ghép đúng 800.000đ | Danh mục mẫu, ngân sách 800.000 | FS201 + FS202, 3 bước | Đúng: FS201 + FS202, 3 bước |
| Hai món cùng giá | Danh mục mẫu, ngân sách 500.000 | FS207 + FS209, 7 bước | Đúng: FS207 + FS209, 7 bước |
| Không ghép một món với chính nó | Danh mục mẫu, ngân sách 180.000 | Không có cặp, 7 bước | Đúng: không có cặp, 7 bước |
| Danh mục rỗng | `[]`, ngân sách 100.000 | `None`, 0 bước; ghép sát không có cặp | Đúng: `(None, 0)` và `(None, None)` |
| Ghép sát 1.000.000đ | Danh mục mẫu, ngân sách 1.000.000 | FS204 + FS205, tổng 980.000đ, dư 20.000đ | Đúng: FS204 + FS205, dư 20.000đ |
| Ngân sách thấp hơn hai món rẻ nhất | Danh mục mẫu, ngân sách 180.000 | Không đủ mua hai món | Đúng: không đủ mua hai món |
| Chèn trong nhóm cùng giá | Thêm FS208 giá 250.000đ | Vị trí 4, thứ tự FS207, FS208, FS209 | Đúng: vị trí 4 |
| Giá, mã, tên không hợp lệ | Giá chữ/ngoài khoảng; mã sai/trùng; tên rỗng | Báo đúng `ValueError`, không thay đổi danh mục | Đúng: các thông báo lỗi khớp đặc tả |
| Danh mục lớn | 300.000 món, không có tổng đúng | Không quá 299.999 lần tính tổng, hoàn thành dưới 2 giây | Đúng: hoàn thành dưới 2 giây trong bộ kiểm tra |

## 7. Độ phức tạp và so sánh với bản vét cạn

Gọi `n` là số phụ kiện.

| Thao tác | Cách vét cạn | Cách hai con trỏ / cách hiện tại |
|---|---|---|
| Tìm cặp đúng | `O(n²)` thời gian, `O(1)` bộ nhớ phụ | `O(n)` thời gian, `O(1)` bộ nhớ phụ |
| Tìm cặp sát nhất | `O(n²)` thời gian, `O(1)` bộ nhớ phụ | `O(n)` thời gian, `O(1)` bộ nhớ phụ |
| Thêm phụ kiện | Nếu phải tìm vị trí rồi chèn vào list: tối đa `O(n)` do dịch phần tử | Kiểm tra mã `O(n)`, tìm vị trí `O(log n)`, chèn list `O(n)`; tổng thể `O(n)` |

Số cặp mà bản vét cạn phải thử trong trường hợp xấu nhất là `n(n - 1) / 2`:

- Với 8 phụ kiện: `8 × 7 / 2 = 28` cặp.
- Với 300.000 phụ kiện: `300.000 × 299.999 / 2 = 44.999.850.000` cặp.

Với hai con trỏ, mỗi bước làm `lo` tăng hoặc `hi` giảm ít nhất một đơn vị. Vì vậy tối đa chỉ có `n - 1 = 299.999` lần tính tổng cho 300.000 phụ kiện. Hai hàm ghép chỉ cần một vòng `while` và không tạo cấu trúc phụ cỡ `n`.

## 8. Kết luận

Hai con trỏ phù hợp vì danh mục đã được xếp tăng dần theo giá. `exact_pair` tìm cặp có tổng đúng, còn `closest_pair` giữ lại tổng hợp lệ lớn nhất để giảm tiền thừa. Khi thêm phụ kiện, cần kiểm tra dữ liệu và chèn theo `(giá, mã)` để duy trì điều kiện đầu vào của hai thuật toán. So với vét cạn, thời gian tìm kiếm giảm từ `O(n²)` xuống `O(n)`, phù hợp với danh mục 300.000 phụ kiện.
