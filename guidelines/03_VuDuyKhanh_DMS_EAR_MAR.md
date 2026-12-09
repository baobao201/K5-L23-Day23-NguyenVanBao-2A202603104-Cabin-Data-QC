# Guideline Thành viên 3: Vũ Duy Khanh (`@o0DzeroK0o` · `2A202603142`)

- **Vai trò**: Phụ trách DMS Sự kiện, EAR, MAR & Kịch bản ([`src/qc_dms.py`](../src/qc_dms.py))
- **Kiểm chéo cho**: Nguyễn Tuấn Điệp (`src/qc_bai3.py`)
- **Người kiểm chéo bài của bạn**: Hồ Trung Kiên

---

## Bước 0. `[LÀM SONG SONG KHI CHỜ LEAD]` Clone repo, Cài môi trường & Tạo file Ô 5

1. Ngay khi Lead gửi URL fork public, clone về máy và cài thư viện (bắt buộc cài `opencv-python` để đọc frame video `.mp4`):
   ```powershell
   git clone <URL_HTTPS_FORK_NHOM>
   cd <TEN_THU_MUC_FORK>
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt opencv-python
   ```
2. Chạy thử 2 lệnh xem biểu đồ EAR và frame DMS trên lô luyện (ảnh `xem_*.png` tự được `.gitignore` bỏ qua):
   ```powershell
   .\.venv\Scripts\python.exe src/xem.py ear luyen/CAB-L01 cab_9002
   .\.venv\Scripts\python.exe src/xem.py dms luyen/CAB-L01 cab_9002 85
   ```
3. Tạo sẵn file tự chấm Ô 5 cá nhân trong `local/`:
   ```powershell
   New-Item -ItemType Directory -Force -Path local
   Copy-Item mau/tu_cham.csv local/tu_cham_2A202603142.csv
   ```
   Điền đủ 6 dòng tự đánh giá vào `local/tu_cham_2A202603142.csv`.

---

## Giai đoạn 1. `[LÀM SONG SONG]` Code [`src/qc_dms.py`](../src/qc_dms.py)

*(Pull `main` sau khi Bảo thông báo đã push khung module)*

1. **Pull `main` và tạo nhánh riêng**:
   ```powershell
   git pull origin main
   git checkout -b feat/dms-khanh
   ```
2. **Mở [`src/qc_dms.py`](../src/qc_dms.py)** (chỉ sửa file này trong `src/`, KHÔNG sửa `src/kiem_cabin.py`). Đã có sẵn `gop_frame` và `diem_dung_duoc`.
3. **Cài đặt chi tiết 3 hàm** (mọi cờ đặt `phan="dms"`, `doi_tuong=clip`):
   - **`todo3_dms_su_kien_vs_frame(L, flag)`** (`muc="cao"`, `bai="DMS"`):
     - Duyệt từng `clip, frs` trong `L["frames"].items()`, lập `fr_by_idx = {int(r["frame"]): r for r in frs}` và lấy `evs = L["events"].get(clip, [])`.
     - **3a. `su_kien_vs_frame` & tên sự kiện lạ**:
       - Với mỗi sự kiện `e` trong `evs`: lấy `s, t, ten = int(e["start"]), int(e["end"]), e["event"]`.
       - Nếu `ten not in SU_KIEN` → `flag("dms", clip, f"{min(s,t)}-{max(s,t)}", "gia_tri_khong_hop_le", "cao", "DMS", ...)`; `continue`.
       - ⚠️ **QUAN TRỌNG**: Nếu `t < s` hoặc `t - s + 1 < SO_FRAME_TOI_THIEU[ten]` → **`continue` bỏ qua** (vì `dms_bang_su_kien` đã bắt rồi; không bỏ qua sẽ cờ nhầm `su_kien_vs_frame` ở ca chớp mắt ngắn `cab_9004` `48-53`!).
       - Xét `seg = [fr_by_idx[f] for f in range(s, t + 1) if f in fr_by_idx]`:
         - `ten == "eyes_closed"`: có bất kỳ frame `r["eye"] == "open"` → `flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS", ...)`.
         - `ten == "yawn"`: số frame `r["mouth"] == "yawn" < len(seg) / 2` → `flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS", ...)`.
         - `ten == "phone"`: số frame `r["gaze"] == "phone" < len(seg) / 2` → `flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS", ...)`.
     - **3b. `frame_thieu_su_kien`**:
       - Duyệt 3 bộ: `("eyes_closed", "eye", "closed", 16)`, `("yawn", "mouth", "yawn", 30)`, `("phone", "gaze", "phone", 30)`.
       - Dùng `runs([r[cot] == val for r in frs])` lấy đoạn `(i_s, i_t)`, đổi ra `f_s, f_t`. Nếu `f_t - f_s + 1 >= nguong`, đếm số frame trong `[f_s, f_t]` được các sự kiện hợp lệ cùng loại (`s <= t`) phủ. Nếu `so_phu < (f_t - f_s + 1) / 2` → `flag("dms", clip, f"{f_s}-{f_t}", "frame_thieu_su_kien", "cao", "DMS", ...)`.
     - **3c. `gia_tri_khong_hop_le` trên `frames.csv`**:
       - Tìm các frame có giá trị ở cột `eye`, `mouth`, `head`, `gaze` nằm ngoài `GIA_TRI[col]`, gộp bằng `gop_frame()` thành `a-b` → `flag("dms", clip, f"{a}-{b}", "gia_tri_khong_hop_le", "cao", "DMS", ...)`.
     - **3d. `chong_lan`**:
       - Hai sự kiện hợp lệ (`s <= t`) cùng `clip`, **cùng `event`** có `max(s1, s2) <= min(t1, t2)` → `flag("dms", clip, f"{max(s1,s2)}-{min(t1,t2)}", "chong_lan", "cao", "DMS", ...)`.
   - **`todo4_dms_ear(L, flag)`** (`muc="cao"`, `bai="DMS × Bài 3"`):
     - Với từng `clip, frs` và từng mắt `mat` in `("mattrai", "matphai")`:
       - Tính danh sách `ear_vals = [ear_mat(diem_dung_duoc(L, clip, int(r["frame"])), mat) for r in frs]`.
       - Lấy `mo = [v for r, v in zip(frs, ear_vals) if r["eye"] == "open" and v is not None]`. Nếu rỗng thì bỏ qua mắt này.
       - Tính ngưỡng riêng của chính clip & mắt đó: `nguong = 0.45 * statistics.median(mo)`. *(Tuyệt đối không dùng ngưỡng cứng 0.2!)*
       - Tìm các đoạn liên tiếp bằng `runs([r["eye"] == "open" and v is not None and v < nguong for r, v in zip(frs, ear_vals)])` dài `>= 5` frame.
     - **Gộp đoạn 2 mắt**: Nếu `mattrai` và `matphai` báo hai đoạn giao nhau trong cùng `clip`, hợp nhất thành **1 khoảng `[min_s, max_t]`** trước khi gọi `flag("dms", clip, f"{a}-{b}", "ear_vs_nhan", "cao", "DMS × Bài 3", ...)` để tránh cờ trùng lặp.
   - **`tuychon_dms_mar_kich_ban(L, flag)`** (+2.5 điểm cộng, `muc="tb"`):
     - `mar_vs_nhan`: Tính `mar_vals` bằng `mar(diem_dung_duoc(...))`. Lấy nền `med_closed = median(mar khi mouth == "closed")` nếu có; dùng ngưỡng `max(0.45, 3.0 * med_closed)` (hoặc `0.45`). Tìm `runs([r["mouth"] != "yawn" and v is not None and v > nguong_mar ...])` dài `>= 10` frame → `flag("dms", clip, f"{f_s}-{f_t}", "mar_vs_nhan", "tb", "DMS × Bài 3", ...)`.
     - `lech_kich_ban` (**bắt buộc `vi_tri=""` để trống!**): Tìm `scenario` của `clip + ".mp4"` trong `L["manifest"]`, tra `L["kich_ban"][scenario]["su_kien_ky_vong"]` (ví dụ `"yawn=2"`, `"eyes_closed=1;yawn=1"`, `"-"` = `{}`). So sánh số lượng từng loại sự kiện hợp lệ của `clip` với kỳ vọng; nếu khác → `flag("dms", clip, "", "lech_kich_ban", "tb", "Ô 1 × DMS", ...)`.
4. **Tự test trên lô luyện `CAB-L01`**:
   ```powershell
   .\.venv\Scripts\python.exe src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
   .\.venv\Scripts\python.exe src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
   ```
   Kiểm tra bắt đủ `ngap_lech`, `nham_khong_su_kien`, `nhan_mat_sai`, `end_nho_hon_start`, `su_kien_qua_ngan` và **0 cờ nhầm** ở `ear_thap_do_kinh`.
5. Push nhánh `feat/dms-khanh` lên GitHub để Kiên review; đồng thời bạn review chéo PR nhánh `feat/bai3-diep` cho Nguyễn Tuấn Điệp.

---

## Giai đoạn 2. `⛔ ĐIỂM ĐỢI` Đợi Lead sinh `ket-qua/report_CAB-B01.csv`

- Đợi Bảo thông báo đã merge 4 nhánh và push `ket-qua/report_CAB-B01.csv` lên `main`.

---

## Giai đoạn 3. `[LÀM SONG SONG]` Kiểm cờ DMS bằng `xem.py`, Cắt ảnh & Báo cáo cá nhân

1. Pull `main` và tạo nhánh `qc/issue-khanh`:
   ```powershell
   git checkout main
   git pull origin main
   git checkout -b qc/issue-khanh
   ```
2. Lọc trong `ket-qua/report_CAB-B01.csv` các cờ `phan == "dms"` thuộc nhóm Sự kiện, EAR, MAR, Kịch bản. Chọn **ít nhất 6–7 cờ** (bắt buộc mở mọi cờ `ear_vs_nhan` và `mar_vs_nhan`).
3. Chạy `xem.py` cho từng cờ:
   ```powershell
   .\.venv\Scripts\python.exe src/xem.py ear lo/CAB-B01 <ma_clip>
   .\.venv\Scripts\python.exe src/xem.py dms lo/CAB-B01 <ma_clip> <frame_giua_doan>
   ```
   - Khi xem `ear_vs_nhan`, nhìn ảnh để phân biệt rõ **lỗi nhãn `eye`** (mắt nhắm thật) với **lỗi điểm Bài 3** (mắt mở nhưng lóa kính làm điểm nhảy) hoặc **hợp lệ** (người đeo kính bình thường).
   - Tạo `ket-qua/issue/` (nếu chưa có), lưu ảnh cắt/biểu đồ với tên **`ket-qua/issue/dms_khanh_<ma_clip>_f<frame>.png`**.
   - Ghi vào file nháp **`ket-qua/_nhap_issue_khanh.csv`** (đúng 11 cột của [`mau/issue_list.csv`](../mau/issue_list.csv), mã tạm `K-01`, `K-02`...).
4. **Kiểm tay ngoài cờ**: Chọn **2 clip DMS không có cờ nào** (hoặc đoạn không cờ), mở `xem.py ear` và vài frame `xem.py dms` kiểm tra lỗi lọt rồi gửi kết quả cho Bảo.
5. Tạo báo cáo cá nhân tại **`report/team/2A202603142_VuDuyKhanh.md`** theo [`mau/bao_cao_ca_nhan.md`](../mau/bao_cao_ca_nhan.md).
6. Commit `ket-qua/_nhap_issue_khanh.csv`, `ket-qua/issue/dms_khanh_*.png`, `report/team/2A202603142_VuDuyKhanh.md` và push nhánh `qc/issue-khanh`.

---

## Giai đoạn 4. `⛔ ĐIỂM ĐỢI CUỐI` Họp chốt lô & Nộp LMS cá nhân

1. Họp nhanh 10 phút với nhóm chốt quyết định `Release / Hold / Rework` trong `group_report.md`.
2. **Đợi Bảo nhắn "ĐÃ CHỐT FORK"**, tự lên LMS cá nhân nộp:
   - **URL fork public** của nhóm.
   - File riêng **`local/tu_cham_2A202603142.csv`** vào mục nộp Ô 5.
