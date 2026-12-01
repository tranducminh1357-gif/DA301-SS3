# BÁO CÁO PHÂN TÍCH HAI BIẾN & KIỂM ĐỊNH TƯƠNG QUAN: NHIỆT ĐỘ VÀ DOANH SỐ TẠI HIGHLANDS COFFEE

**Mã bài tập:** `DA301_S03_BTVN_M3_BT1` | **Công cụ:** Google Antigravity & Python Sandbox (`highlands_m3_bivariate.py`)

---

## 1. Tóm tắt Phương pháp và Kết quả Tính toán (Python Sandbox)

### 1.1. Tiền kiểm tra & Đối soát Control Totals
- **Nguồn dữ liệu:** `highlands_store_orders.csv` (`480` đơn, tổng `29.883.000 VNĐ`, `681` ly) tổng hợp theo `31` ngày tháng 10/2024 và ghép (merge) với `highlands_daily_weather.csv` (`93` bản ghi thời tiết 3 miền).
- **Nhiệt độ & Lượng mưa trung bình 3 miền (`n = 93`):** Miền Bắc (`24,33°C`, mưa `4,88 mm`, Footfall `97,47`), Miền Trung (`26,74°C`, mưa `11,05 mm`, Footfall `91,98`), Miền Nam (`28,72°C`, mưa `5,66 mm`, Footfall `100,06`).

### 1.2. Kết quả Kiểm định Tương quan Pearson (`r`, `p-value`)
| Cặp biến kiểm định | Phạm vi mẫu | Hệ số Pearson (`r`) | `p-value` | Mức độ & Ý nghĩa thống kê ($\alpha = 0,05$) |
| :--- | :---: | :---: | :---: | :--- |
| **`rainfall_mm` vs `peak_footfall_index`** | 93 bản ghi | **`-0,8326`** | **`1,24e-46`** | Nghịch rất mạnh, có ý nghĩa thống kê |
| `avg_temp_c` vs `Traditional Coffee` | 31 ngày | **`-0,4272`** | **`0,0109`** | Nghịch trung bình, có ý nghĩa thống kê |
| `avg_temp_c` vs `daily_revenue_vnd` | 31 ngày | `-0,2042` | `0,2613` | Nghịch yếu, **chưa có ý nghĩa thống kê** |
| `avg_temp_c` vs `daily_units` | 31 ngày | `-0,2362` | `0,1905` | Nghịch yếu, chưa có ý nghĩa thống kê |
| `avg_temp_c` vs `Freeze` / `Tea` | 31 ngày | `-0,1301` / `+0,0202` | `0,4797` / `0,9135` | Không có tương quan tuyến tính rõ rệt |
| `avg_footfall` vs `daily_revenue_vnd` | 31 ngày | `+0,1818` | `0,3195` | Thuận yếu (do đơn hàng gộp 3 miền) |

### 1.3. So sánh Ngày thường vs Cuối tuần (`is_weekend`, `n = 31` ngày)
- **Ngày thường (`is_weekend = 0`):** `14,39` đơn/ngày | `20,78` ly/ngày | **`914.782,61 VNĐ/ngày`** | Footfall `93,25`.
- **Cuối tuần (`is_weekend = 1`):** `18,62` đơn/ngày | `25,38` ly/ngày | **`1.105.375,00 VNĐ/ngày`** (**+20,83%**) | Footfall `105,85`.

---

## 2. Nhận định Chuyên sâu (Kèm Minh chứng Số liệu)

1. **Nhiệt độ không tác động trực tiếp mạnh lên tổng doanh thu ngày (`r = -0,2042`, `p = 0,2613`), nhưng lại tác động có ý nghĩa lên `Traditional Coffee` (`r = -0,4272`, `p = 0,0109`):** Khi nhiệt độ bình quân tăng, doanh thu nhóm Cà phê truyền thống có xu hướng giảm đáng kể. Trong khi đó, `Freeze` và `Tea` ổn định quanh mức nhiệt `24–29°C`, không phụ thuộc tuyến tính vào biến động nhiệt độ tháng 10.
2. **Lượng mưa mới là yếu tố thời tiết chi phối mạnh nhất lưu lượng khách (`r = -0,8326`, `p = 1,24e-46`), còn cuối tuần là động lực tăng doanh thu (+20,83%):** Miền Trung có lượng mưa bình quân cao nhất (`11,05 mm/ngày`) kéo chỉ số Footfall xuống thấp nhất (`91,98`), ngược lại Miền Nam mưa ít hơn (`5,66 mm`) đạt Footfall `100,06`. Tuy nhiên, cần phân biệt **tương quan không đồng nghĩa nhân quả tuyệt đối** ở cấp chuỗi vì `highlands_store_orders.csv` không gắn `region` trực tiếp cho từng `store_id` để ghép theo từng miền.

---

## 3. Khuyến nghị Hành động cho Ban Điều hành Highlands Coffee

| Thứ tự ưu tiên | Hành động cụ thể | Nguồn lực cần thiết | Tác động tài chính kỳ vọng |
| :---: | :--- | :--- | :--- |
| **Ưu tiên 1** | **Đẩy mạnh Delivery & Flash Sale ngày mưa (đặc biệt tại Miền Trung):** Kích hoạt voucher miễn phí giao hàng trên GrabFood/ShopeeFood khi dự báo `rainfall_mm > 8 mm` để bù đắp sụt giảm Footfall (`r = -0,8326`). | Marketing + Đối tác Delivery (2 tuần) | Bù đắp `10–15%` lượng đơn mất do mưa tại các cửa hàng mặt tiền. |
| **Ưu tiên 2** | **Tối ưu thực đơn theo nhiệt độ & Cuối tuần:** Đẩy mạnh truyền thông `Freeze`/`Tea` giải nhiệt khi trời nóng (`Traditional Coffee` giảm khi nhiệt tăng) và tung Combo nhóm 3–4 ly vào cuối tuần (`is_weekend = 1`). | Quản lý ngành hàng + POS App (1 tháng) | Tận dụng đà tăng `+20,83%` của cuối tuần để nâng doanh thu tháng thêm `+6–9%`. |

---

### Minh chứng Prompt điều phối AI Agent
```text
Chạy highlands_m3_bivariate.py trong Python Sandbox trên highlands_store_orders.csv (480 dòng) và highlands_daily_weather.csv (93 dòng): tính hệ số tương quan Pearson (r, p-value) giữa nhiệt độ, lượng mưa, Footfall và doanh thu ngày/ngành hàng, đồng thời so sánh hiệu suất ngày thường vs cuối tuần.
```

