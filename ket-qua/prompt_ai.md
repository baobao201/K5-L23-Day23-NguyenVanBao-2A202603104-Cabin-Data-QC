# Nhờ trợ lý AI viết quy tắc kiểm QC — Day 23 · Cabin Data QC

- **Thành viên thực hiện**: Hồ Trung Kiên (`2A202603090` · `@TrungKien0905`)
- **Nhóm**: Sói cô độc (L2)
- **Quy tắc chọn làm**: `todo1_hoso_phieu` (TODO-1 · Ô 2: Kiểm tra phiếu đồng ý cho dữ liệu thật trong `src/qc_hoso.py`)

---

## 1. Prompt đủ 4 phần gửi cho trợ lý AI

> *(Nguyên tắc an toàn dữ liệu: chỉ cung cấp schema bảng CSV và dữ liệu giả lập đã giả danh hóa; tuyệt đối không dán ảnh mặt, video hay thông tin cá nhân thật vào trợ lý AI.)*

```text
Hãy viết hàm Python `todo1_hoso_phieu(L, flag)` cho module `src/qc_hoso.py` theo đúng 4 phần sau:

1. Dữ liệu vào:
   - `L["manifest"]`: danh sách dict đọc từ `hoso/manifest.csv`, gồm các cột:
     `file, person_id, scenario, camera, light, source, consent_id, ghi_chu`.
     Trong đó `source` nhận giá trị `"real"` (dữ liệu người thật) hoặc `"synth"` (dữ liệu tổng hợp).
   - `L["phieu"]`: dict ánh xạ `consent_id -> dict` đọc từ `hoso/phieu_dong_y.csv`, gồm các cột:
     `consent_id, person_id, phien_ban, muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi, nguoi_tick, trang_thai, ngay_rut`.
     6 ô tick nhận `"1"` (đã tick) hoặc `"0"` (chưa tick); `nguoi_tick` hợp lệ là `"nguoi_tham_gia"`;
     `trang_thai` hợp lệ là `"hieu_luc"` (khác `"da_rut"`).

2. Quy tắc kiểm tra (trích từ guideline Day 23 · Ô 2 và `docs/ma-quy-tac.md`, không tự suy đoán):
   - Chỉ kiểm tra các dòng có `r["source"] == "real"`. Bỏ qua hoàn toàn dòng `source == "synth"` (dữ liệu tổng hợp không có người thật nên `consent_id` trống là hợp lệ).
   - Chuẩn hóa `cid = r["consent_id"].strip()`.
   - Kiểm tra theo thứ tự ưu tiên:
     a) Nếu `cid` trống -> gắn cờ `thieu_phieu`.
     b) Nếu `cid` không tồn tại trong `L["phieu"]` -> gắn cờ `phieu_khong_ton_tai`.
     c) Nếu `L["phieu"][cid]["person_id"] != r["person_id"]` -> gắn cờ `phieu_sai_nguoi`.
     d) Nếu phiếu thiếu bất kỳ ô nào trong 6 ô tick (`muc_dich`, `du_lieu`, `thoi_han`, `rut_lai`, `lien_he`, `don_vi` != `"1"`), HOẶC `nguoi_tick != "nguoi_tham_gia"`, HOẶC `trang_thai != "hieu_luc"` -> gắn cờ `phieu_khong_hop_le` kèm rõ lý do.

3. Kết quả ra:
   - Gọi hàm `flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet)` để sinh dòng cho `ket-qua/report_CAB-B01.csv` (7 cột):
     - `phan = "hoso"`
     - `doi_tuong = r["file"]`
     - `vi_tri = "consent_id"`
     - `quy_tac` = một trong 4 mã: `thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`, `phieu_khong_hop_le`
     - `muc = "cao"`
     - `bai = "Ô 2"`
     - `chi_tiet`: mô tả ngắn nguyên nhân cụ thể.

4. Ràng buộc:
   - Chỉ dùng thư viện chuẩn Python, không dùng thư viện ngoài, không đọc ảnh/video.
   - Code ngắn gọn (dưới ~30 dòng), dễ đọc, không import `kiem_cabin`.
```

---

## 2. Bộ thử nghiệm trước khi tin (5 ca SAI cố ý & 5 ca ĐÚNG hợp lệ)

### Bảng phiếu đồng ý giả lập (`phieu_dong_y` giả danh hóa)

| `consent_id` | `person_id` | 6 ô tick (`muc_dich..don_vi`) | `nguoi_tick` | `trang_thai` | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| `C901` | `P901` | `1,1,1,1,1,1` | `nguoi_tham_gia` | `hieu_luc` | Phiếu hợp lệ |
| `C902` | `P902` | `1,1,1,1,1,1` | `nguoi_tham_gia` | `hieu_luc` | Phiếu hợp lệ |
| `C904` | `P904` | `1,1,1,0,1,1` (`rut_lai=0`) | `nguoi_tham_gia` | `hieu_luc` | Thiếu ô tick `rut_lai` |
| `C905` | `P905` | `1,1,1,1,1,1` | `nhan_vien` | `da_rut` | Nhân viên tick sẵn & đã rút |

### Bộ A — 5 ca SAI cố ý (kỳ vọng: **5 cờ**)

| # | `file` | `person_id` | `source` | `consent_id` | Lỗi cố ý cài vào | Mã quy tắc kỳ vọng |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `mock_err_01.mp4` | `P901` | `real` | *(trống)* | Clip thật nhưng thiếu `consent_id` | `thieu_phieu` |
| 2 | `mock_err_02.mp4` | `P902` | `real` | `C999` | Mã phiếu không tồn tại trong bảng phiếu | `phieu_khong_ton_tai` |
| 3 | `mock_err_03.mp4` | `P903` | `real` | `C901` | Phiếu `C901` của `P901`, không khớp `P903` | `phieu_sai_nguoi` |
| 4 | `mock_err_04.mp4` | `P904` | `real` | `C904` | Phiếu thiếu tick mục `rut_lai` | `phieu_khong_hop_le` |
| 5 | `mock_err_05.mp4` | `P905` | `real` | `C905` | Phiếu do `nhan_vien` tick & `trang_thai=da_rut` | `phieu_khong_hop_le` |

### Bộ B — 5 ca ĐÚNG hợp lệ (kỳ vọng: **0 cờ**)

| # | `file` | `person_id` | `source` | `consent_id` | Lý do hợp lệ |
| --- | --- | --- | --- | --- | --- |
| 1 | `mock_ok_01.mp4` | `P901` | `real` | `C901` | Clip thật có phiếu đủ 6 ô tick, tự nguyện, còn hiệu lực |
| 2 | `mock_ok_02.mp4` | `P901` | `real` | `C901` | Clip thật thứ hai của cùng `P901` dùng chung phiếu hợp lệ |
| 3 | `mock_ok_03.png` | `SYN-9001` | `synth` | *(trống)* | Dữ liệu synthetic không có người thật -> không cần phiếu |
| 4 | `mock_ok_04.png` | `SYN-9002` | `synth` | *(trống)* | Dữ liệu synthetic khác -> vẫn phải bỏ qua |
| 5 | `mock_ok_05.mp4` | `P902` | `real` | `" C902 "` | Mã phiếu hợp lệ có khoảng trắng thừa hai đầu (kiểm tra `.strip()`) |

### Kết quả chạy thực tế trên `src/qc_hoso.py`

Chạy trực tiếp hàm `qc_hoso.todo1_hoso_phieu` trên hai bộ dữ liệu giả lập trên:

```text
SAI (ky vong 5 co) -> 5 co
  hoso,mock_err_01.mp4,consent_id,thieu_phieu,cao,Ô 2,clip thật (P901) chưa có consent_id
  hoso,mock_err_02.mp4,consent_id,phieu_khong_ton_tai,cao,Ô 2,mã phiếu C999 không tồn tại trong phieu_dong_y.csv
  hoso,mock_err_03.mp4,consent_id,phieu_sai_nguoi,cao,Ô 2,phiếu C901 thuộc P901, không khớp P903
  hoso,mock_err_04.mp4,consent_id,phieu_khong_hop_le,cao,Ô 2,phiếu C904 không hợp lệ (thiếu tick rut_lai)
  hoso,mock_err_05.mp4,consent_id,phieu_khong_hop_le,cao,Ô 2,phiếu C905 không hợp lệ (nguoi_tick=nhan_vien; trang_thai=da_rut)
DUNG (ky vong 0 co) -> 0 co
```

- **Bộ 5 ca SAI cố ý**: ra **5/5 cờ**, đúng 100% mã quy tắc và cột `chi_tiet`.
- **Bộ 5 ca ĐÚNG hợp lệ**: ra **0/5 cờ** (không cờ nhầm dòng `synth` hay chuỗi có khoảng trắng thừa).
- **Kiểm chứng thêm trên lô luyện `luyen/CAB-L01`**: đạt **100% Recall** cho toàn bộ lỗi phiếu (`thieu_phieu: 1/1`, `phieu_da_rut: 1/1`, `phieu_thieu_muc: 1/1`) và **0 cờ nhầm** trên 21 dòng `synth_khong_phieu`.

---

## 3. Nhận xét & những chỗ đã sửa từ code AI viết ban đầu

Khi chạy thử bản nháp đầu tiên do AI sinh ra trên dữ liệu thật của `CAB-L01` và 10 ca thử nghiệm, nhóm phát hiện và tự sửa 3 điểm sau:

1. **Sửa điều kiện lọc nguồn dữ liệu (`"synth"` thay vì `"synthetic"`)**:
   - *Lỗi bản nháp AI*: AI viết `if r["source"] == "synthetic": continue` vì tự đoán theo từ tiếng Anh. Trong `manifest.csv` của khoá, cột `source` dùng `"real"` và `"synth"`, nên điều kiện của AI làm cờ nhầm toàn bộ 21 dòng synthetic ở `CAB-L01` và 54 dòng ở `CAB-B01`.
   - *Cách sửa*: Đổi thành `if r["source"] != "real": continue` để an toàn tuyệt đối.
2. **Tách đúng 4 mã quy tắc và không bỏ sót lý do trên cùng một phiếu**:
   - *Lỗi bản nháp AI*: Bản nháp dùng `elif` giữa 3 lỗi hợp lệ của phiếu (thiếu ô tick, `nguoi_tick`, `trang_thai`), khiến ca như `C905` vừa có `nguoi_tick=nhan_vien` vừa `trang_thai=da_rut` chỉ in ra một lý do đầu tiên; đồng thời bản nháp quên `.strip()` ở `consent_id` nên `mock_ok_05.mp4` (`" C902 "`) bị báo nhầm `phieu_khong_ton_tai`.
   - *Cách sửa*: Gom tất cả lý do sai của phiếu vào list `ly_do` rồi báo 1 cờ `phieu_khong_hop_le` kèm đủ chi tiết, đồng thời `.strip()` các chuỗi khóa trước khi tra cứu.
3. **Bật công tắc tắt checker cơ bản trong `src/qc_hoso.py`**:
   - *Vấn đề*: Dù `todo1_hoso_phieu` đã đúng, nếu quên bật `DA_LAM_TODO1 = True` thì `kiem_cabin.py` vẫn chạy `hoso_thieu_phieu_co_ban` và tiếp tục bắn cờ nhầm trên toàn bộ ảnh synthetic.
   - *Cách sửa*: Bật `DA_LAM_TODO1 = True` (cùng `DA_LAM_DANH_TINH = True`) và xác nhận lại bằng `src/cham_report.py` ra **0 cờ nhầm** trên `CAB-L01`.
