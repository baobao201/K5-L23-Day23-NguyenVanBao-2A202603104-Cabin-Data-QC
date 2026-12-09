# Guideline Thành viên 2: Hồ Trung Kiên (`@TrungKien0905` · `2A202603090`)

- **Vai trò**: Phụ trách Hồ sơ (Ô 1–3, [`src/qc_hoso.py`](../src/qc_hoso.py)) & Quy tắc nhờ AI (`ket-qua/prompt_ai.md` — 10đ)
- **Kiểm chéo cho**: Vũ Duy Khanh (`src/qc_dms.py`)
- **Người kiểm chéo bài của bạn**: Nguyễn Văn Bảo

---

## Bước 0. `[LÀM SONG SONG KHI CHỜ LEAD]` Clone repo, Cài môi trường & Tạo file Ô 5

1. Ngay khi Lead gửi URL fork public, clone về máy và cài thư viện:
   ```powershell
   git clone <URL_HTTPS_FORK_NHOM>
   cd <TEN_THU_MUC_FORK>
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt opencv-python
   ```
2. Đọc nhanh [`docs/ma-quy-tac.md`](../docs/ma-quy-tac.md), [`mau/prompt_ai.md`](../mau/prompt_ai.md) và các file CSV trong `luyen/CAB-L01/hoso/`.
3. Tạo sẵn file tự chấm Ô 5 cá nhân (thư mục `local/` được `.gitignore` bỏ qua, **không** đẩy lên Git):
   ```powershell
   New-Item -ItemType Directory -Force -Path local
   Copy-Item mau/tu_cham.csv local/tu_cham_2A202603090.csv
   ```
   Điền đủ 6 dòng tự đánh giá Day 16 → Day 23 vào `local/tu_cham_2A202603090.csv`.

---

## Giai đoạn 1A. `[LÀM SONG SONG]` Code [`src/qc_hoso.py`](../src/qc_hoso.py)

*(Pull `main` sau khi Bảo thông báo đã push khung module)*

1. **Pull `main` và tạo nhánh riêng**:
   ```powershell
   git pull origin main
   git checkout -b feat/hoso-kien
   ```
2. **Mở [`src/qc_hoso.py`](../src/qc_hoso.py)** (chỉ sửa file này trong `src/`, KHÔNG sửa `src/kiem_cabin.py`):
   - **Bật 2 công tắc ở đầu file** khi cài đặt xong hai hàm đầu tiên:
     ```python
     DA_LAM_DANH_TINH = True
     DA_LAM_TODO1 = True
     ```
     *(Việc bật 2 biến này sẽ tự động thay thế `hoso_danh_tinh_co_ban` và tắt `hoso_thieu_phieu_co_ban` trong `kiem_cabin.py`, giúp không bị cờ nhầm `"GPS tắt"` và 21 dòng `synth`!)*
3. **Cài đặt chi tiết 4 hàm** (mọi cờ đều đặt `phan="hoso"`):
   - **`hoso_danh_tinh_chuan(L, flag)`**:
     - Duyệt từng `r` trong `L["manifest"]`, kiểm riêng từng cột `("file", r["file"])` và `("ghi_chu", r["ghi_chu"])`:
       - Nếu khớp tên `r"[A-Z][a-z]+_[A-Z][a-z]+"` → `flag("hoso", r["file"], col, "danh_tinh_ten", "cao", "Ô 2", ...)`.
       - Nếu chuỗi vừa có `r"(?i)\bgps\b"` **VÀ** có cặp tọa độ số thực `r"-?\d{1,2}\.\d{3,}\s*,\s*-?\d{2,3}\.\d{3,}"` → `flag("hoso", r["file"], col, "danh_tinh_gps", "cao", "Ô 2", ...)`. *(Tuyệt đối không cờ dòng chỉ ghi `"GPS tắt"`!)*
   - **`todo1_hoso_phieu(L, flag)`**:
     - Duyệt từng `r` trong `L["manifest"]`. **Nếu `r["source"] != "real"` → `continue`** (`synth` không cần phiếu!).
     - Đặt `cid = r["consent_id"].strip()`, `f = r["file"]`:
       1. `not cid` → `flag("hoso", f, "consent_id", "thieu_phieu", "cao", "Ô 2", ...)`
       2. `cid not in L["phieu"]` → `flag("hoso", f, "consent_id", "phieu_khong_ton_tai", "cao", "Ô 2", ...)`
       3. `L["phieu"][cid]["person_id"] != r["person_id"]` → `flag("hoso", f, "consent_id", "phieu_sai_nguoi", "cao", "Ô 2", ...)`
       4. Ngược lại, lấy `p = L["phieu"][cid]`: kiểm tra đủ 6 ô tick `("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")` đều `== "1"`, `p["nguoi_tick"] == "nguoi_tham_gia"` và `p["trang_thai"] == "hieu_luc"`. Nếu sai bất kỳ điều kiện nào → `flag("hoso", f, "consent_id", "phieu_khong_hop_le", "cao", "Ô 2", ...)`.
   - **`todo2_hoso_chia_tap_ma_tran(L, flag)`**:
     - `synth_trong_test`: Nếu `r["source"] != "real"` và `L["chia_tap"].get(r["file"]) == "test"` → `flag("hoso", r["file"], "split", "synth_trong_test", "cao", "Ô 3", ...)`.
     - `ro_ri_nguoi`: Gom các `split` theo `person_id`. Nếu `"train" in splits and "test" in splits` → báo 1 cờ mỗi `person_id`: `flag("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 3", ...)`.
     - `o_thieu`: Đếm số clip `r["source"] == "real"` theo `(L["nguoi"][r["person_id"]]["phu_kien"], r["light"])`. Duyệt đủ tổ hợp `L["muc_tieu"]["hang"] × L["muc_tieu"]["cot"]`, nếu `dem < L["muc_tieu"]["muc_tieu_moi_o"]` → `flag("hoso", "ma_tran", f"{pk}|{lt}", "o_thieu", "tb", "Ô 1", ...)`.
   - **`tuychon_danh_tinh_nang_cao(L, flag)`** (+2.5 điểm cộng):
     - Kiểm cột `"file"` và `"ghi_chu"`:
       - `danh_tinh_ten_nang_cao`: Tên viết thường dạng `ho.ten.dem_...` hoặc `ho_ten_...` theo họ Việt phổ biến (không trùng regex `Ho_Ten` ở hàm chuẩn).
       - `danh_tinh_gps_nang_cao`: Có cặp tọa độ số thực `r"-?\d{1,2}\.\d{3,}\s*,\s*-?\d{2,3}\.\d{3,}"` nhưng **không** có chữ `GPS`/`gps`.
       - `danh_tinh_bien_so`: Biển số xe kiểu `r"\b\d{2}[A-Z]{1,2}-\d{3}(?:\.\d{2}|\d{2})\b"` (như `30A-512.34`).
4. **Tự test trên lô luyện `CAB-L01`**:
   ```powershell
   .\.venv\Scripts\python.exe src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
   .\.venv\Scripts\python.exe src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
   ```
   Kiểm tra mọi loại lỗi `hoso` đạt Recall 100% (`ten_that: 1/1`, `gps: 1/1`, `thieu_phieu: 1/1`, `phieu_da_rut: 1/1`, `phieu_thieu_muc: 1/1`, `synth_trong_test: 2/2`, `ro_ri_nguoi: 1/1`, `o_thieu: 3/3`) và **0 cờ nhầm** `gps_bay`, `synth_khong_phieu`.

---

## Giai đoạn 1B. `[LÀM SONG SONG NGAY TRONG GĐ 1]` Tạo `ket-qua/prompt_ai.md` (10 điểm)

1. Copy mẫu:
   ```powershell
   Copy-Item mau/prompt_ai.md ket-qua/prompt_ai.md
   ```
2. Chọn 1 quy tắc (khuyên chọn `todo1_hoso_phieu` hoặc `todo4_dms_ear`), trình bày rõ trong `ket-qua/prompt_ai.md`:
   - **Prompt đủ 4 phần** (Dữ liệu vào, Quy tắc trích từ guideline, Kết quả ra 7 cột CSV, Ràng buộc thư viện chuẩn & độ dài; **không** dán ảnh mặt/PII thật).
   - **Thử nghiệm 5 ca SAI cố ý** (dán bảng dữ liệu giả lập + output chạy thật ra **đủ 5 cờ**).
   - **Thử nghiệm 5 ca ĐÚNG hợp lệ** (dán bảng dữ liệu giả lập + output chạy thật ra **0 cờ**).
   - **Nhận xét sửa lỗi code AI**: Ghi cụ thể chỗ AI làm thiếu/sai ban đầu (ví dụ quên bỏ qua `source=synth` hoặc gộp sai mã `quy_tac`) và cách bạn đã sửa.
3. Commit `src/qc_hoso.py` và `ket-qua/prompt_ai.md`, push nhánh `feat/hoso-kien` tạo PR để Bảo review; đồng thời bạn review chéo PR nhánh `feat/dms-khanh` cho Vũ Duy Khanh.

---

## Giai đoạn 2. `⛔ ĐIỂM ĐỢI` Đợi Lead sinh `ket-qua/report_CAB-B01.csv`

- **KHÔNG** viết danh sách issue chính thức trước khi Bảo merge 4 nhánh và push `ket-qua/report_CAB-B01.csv` lên `main`.

---

## Giai đoạn 3. `[LÀM SONG SONG]` Kiểm cờ Hồ sơ & Viết Báo cáo cá nhân

1. Pull `main` và tạo nhánh mới:
   ```powershell
   git checkout main
   git pull origin main
   git checkout -b qc/issue-kien
   ```
2. Mở `ket-qua/report_CAB-B01.csv`, lọc `phan == "hoso"`. Chọn **ít nhất 6–8 cờ Hồ sơ** trải đều các quy tắc (`danh_tinh_*`, `thieu_phieu`, `phieu_*`, `synth_trong_test`, `ro_ri_nguoi`, `o_thieu`).
3. Đối chiếu từng cờ trong các file ở `lo/CAB-B01/hoso/` (`manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv`, `nguoi_tham_gia.csv`, `muc_tieu.json`), ghi vào file nháp **`ket-qua/_nhap_issue_kien.csv`** (đúng 11 cột của [`mau/issue_list.csv`](../mau/issue_list.csv), mã tạm `H-01`, `H-02`...):
   - Ở cột `anh_cat_hoac_toa_do`: ghi rõ **`tên bảng · khóa dòng · tên cột`** (ví dụ: `"phieu_dong_y.csv · C018 · trang_thai=da_rut"`).
4. **Kiểm tay ngoài cờ**: Chọn ngẫu nhiên **10 dòng trong `lo/CAB-B01/hoso/manifest.csv` không bị cờ nào**, tra chéo phiếu & chia tập xem có lọt lỗi nào không rồi nhắn kết quả cho Bảo điền Ô 4 `group_report.md`.
5. Tạo báo cáo cá nhân tại **`report/team/2A202603090_HoTrungKien.md`** theo [`mau/bao_cao_ca_nhan.md`](../mau/bao_cao_ca_nhan.md).
6. Commit `ket-qua/_nhap_issue_kien.csv` và `report/team/2A202603090_HoTrungKien.md`, push nhánh `qc/issue-kien`.

---

## Giai đoạn 4. `⛔ ĐIỂM ĐỢI CUỐI` Họp chốt lô & Nộp LMS cá nhân

1. Họp nhanh 10 phút với nhóm chốt quyết định `Release / Hold / Rework` và rà soát fork cùng Bảo.
2. **Đợi Bảo nhắn "ĐÃ CHỐT FORK"**, tự lên LMS cá nhân nộp:
   - **URL fork public** của nhóm.
   - File riêng **`local/tu_cham_2A202603090.csv`** vào mục nộp Ô 5.
