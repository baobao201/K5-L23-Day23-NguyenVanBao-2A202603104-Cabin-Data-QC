# Guideline Thành viên 4: Nguyễn Tuấn Điệp (`@diepnguyentuan` · `2A202603057`)

- **Vai trò**: Phụ trách Bài 3 Landmark 50 ([`src/qc_bai3.py`](../src/qc_bai3.py)) & Đồng kiểm 50% cờ OMS mức `cao`
- **Kiểm chéo cho**: Nguyễn Văn Bảo (`src/qc_oms.py`)
- **Người kiểm chéo bài của bạn**: Vũ Duy Khanh

---

## Bước 0. `[LÀM SONG SONG KHI CHỜ LEAD]` Clone repo, Cài môi trường & Tạo file Ô 5

1. Ngay khi Lead gửi URL fork public, clone về máy và cài thư viện:
   ```powershell
   git clone <URL_HTTPS_FORK_NHOM>
   cd <TEN_THU_MUC_FORK>
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt opencv-python
   ```
2. Chạy thử `xem.py` cho cả DMS (Bài 3) và OMS trên lô luyện để quen quy ước màu (`xanh = trái ảnh`, `đỏ = phải ảnh`, `vòng rỗng = Occluded`):
   ```powershell
   .\.venv\Scripts\python.exe src/xem.py dms luyen/CAB-L01 cab_9002 170
   .\.venv\Scripts\python.exe src/xem.py oms luyen/CAB-L01 10
   ```
3. Tạo sẵn file tự chấm Ô 5 cá nhân trong `local/`:
   ```powershell
   New-Item -ItemType Directory -Force -Path local
   Copy-Item mau/tu_cham.csv local/tu_cham_2A202603057.csv
   ```
   Điền đủ 6 dòng tự đánh giá vào `local/tu_cham_2A202603057.csv`.

---

## Giai đoạn 1. `[LÀM SONG SONG]` Code [`src/qc_bai3.py`](../src/qc_bai3.py)

*(Pull `main` sau khi Bảo thông báo đã push khung module)*

1. **Pull `main` và tạo nhánh riêng**:
   ```powershell
   git pull origin main
   git checkout -b feat/bai3-diep
   ```
2. **Mở [`src/qc_bai3.py`](../src/qc_bai3.py)** (chỉ sửa file này trong `src/`, KHÔNG sửa `src/kiem_cabin.py`). Đã có sẵn `gop_frame` và `diem_dung_duoc`.
3. **Cài đặt chi tiết 2 hàm** (mọi cờ đặt `phan="dms"`, `doi_tuong=clip`, `vi_tri=f"{a}-{b}"`):
   - **`todo5_bai3_cau_truc(L, flag)`** (`muc="cao"`, `bai="Bài 3"`):
     - Duyệt từng `clip, frs` trong `L["frames"].items()`, thu thập 4 list số frame lỗi: `f_trung`, `f_thieu`, `f_occ_out`, `f_dao`.
     - Với mỗi `fr` (`f = int(fr["frame"])`, `rows = L["diem"].get((clip, f), [])`):
       1. `trung_point_id`: Gom theo `r["group"]`. Nếu trong cùng 1 group có `int(r["point_id"])` xuất hiện `> 1` lần → thêm `f` vào `f_trung`.
       2. `thieu_skeleton`: Lấy `present_ids = {int(r["point_id"]) for r in rows}`. Nếu có bất kỳ bộ phận nào trong `SKELETON.items()` mà `not (set(ds_id) & present_ids)` (tức **không có dòng CSV nào** cho bộ phận đó, hoặc `not rows`) → thêm `f` vào `f_thieu`.
          - ⚠️ **Bẫy khẩu trang**: Khi đeo khẩu trang, các điểm môi `30..49` có `outside == "1"` và `x == ""`, nhưng **vẫn có dòng** trong `face_points.csv` → đó là ca hợp lệ, **KHÔNG** cờ `thieu_skeleton`!
       3. `occ_va_out`: Có dòng `r` trong `rows` mà `r["occluded"] == "1" and r["outside"] == "1"` → thêm `f` vào `f_occ_out`.
       4. `dao_trai_phai`: Tạo dict `xs = {int(r["point_id"]): float(r["x"]) for r in rows if r["x"] != "" and r["outside"] == "0"}`. Tính `mean_x(mattrai 14..21)` và `mean_x(matphai 22..29)`; tính `mean_x(longmaytrai 0..4)` và `mean_x(longmayphai 5..9)`. Nếu `mean_x(mattrai) >= mean_x(matphai)` hoặc `mean_x(longmaytrai) >= mean_x(longmayphai)` → thêm `f` vào `f_dao`.
     - Cuối mỗi `clip`, gọi `gop_frame(...)` cho từng list và gắn cờ với mã tương ứng (`trung_point_id`, `thieu_skeleton`, `occ_va_out`, `dao_trai_phai`).
   - **`tuychon_bai3_vi_tri(L, flag)`** (+2.5 điểm cộng):
     - `diem_ngoai_hop` (`muc="tb"`, `bai="Bài 3"`): Lấy hộp mặt `[x1, y1, x2, y2]` từ `fr`, dung sai nhỏ `pad = 2.0`. Nếu có điểm trong `diem_dung_duoc(L, clip, f)` nằm ngoài `[x1 - pad, x2 + pad] × [y1 - pad, y2 + pad]` → gộp đoạn bằng `gop_frame` và gắn cờ.
     - `nhay_diem` (`muc="tb"`, `bai="Bài 3"`): Với từng skeleton, tính độ lệch tâm skeleton tại frame `f` so với frame lân cận `f - 1` và `f + 1` (sau khi trừ dịch chuyển tâm hộp mặt; với 1 frame nhảy đơn lẻ như `cab_9001` frame `150`, frame `150` lệch hẳn khỏi trung bình của `149` và `151` `> 0.10 * (x2 - x1)`). Chỉ ghi nhận đúng frame bị nhảy để bắt chuẩn `150-150`.
     - `thu_tu_doc` (`muc="thap"`, `bai="Bài 3"`): Kiểm tra `mean_y(mắt 14..29) < mean_y(mũi 10..13) < mean_y(miệng 30..49)` (trên tọa độ ảnh `y` tăng từ trên xuống). Nếu vi phạm → gộp đoạn và gắn cờ mức **`"thap"`** (vì ngửa mặt với camera táp-lô là hợp lệ).
4. **Tự test trên lô luyện `CAB-L01`**:
   ```powershell
   .\.venv\Scripts\python.exe src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
   .\.venv\Scripts\python.exe src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
   ```
   Kiểm tra bắt đủ `dao_trai_phai` (`cab_9002 160-190`), `trung_point_id` (`cab_9003 40-49`), `occ_va_out` (`cab_9003 300-310`), `nhay_diem` (`cab_9001 150-150`), `diem_ngoai_hop` (`cab_9004 260-260`) và **0 cờ nhầm** ở `khau_trang_outside`.
5. Push nhánh `feat/bai3-diep` lên GitHub để Khanh review; đồng thời bạn review chéo PR nhánh `feat/oms-bao` cho Lead Nguyễn Văn Bảo.

---

## Giai đoạn 2. `⛔ ĐIỂM ĐỢI` Đợi Lead sinh `ket-qua/report_CAB-B01.csv` & chia cờ OMS

- Đợi Bảo merge 4 nhánh, push `ket-qua/report_CAB-B01.csv` lên `main` và gửi danh sách **50% cờ OMS mức `cao`** giao cho bạn.

---

## Giai đoạn 3. `[LÀM SONG SONG]` Kiểm cờ Bài 3 + 50% OMS cao, Cắt ảnh & Báo cáo cá nhân

1. Pull `main` và tạo nhánh `qc/issue-diep`:
   ```powershell
   git checkout main
   git pull origin main
   git checkout -b qc/issue-diep
   ```
2. Tạo `ket-qua/issue/` (nếu chưa có) và xác nhận 2 nhóm cờ trên `lo/CAB-B01`:
   - **Nhóm A — Cờ DMS Bài 3** (ít nhất 4–5 cờ): Chạy `.\.venv\Scripts\python.exe src/xem.py dms lo/CAB-B01 <ma_clip> <frame>`, cắt ảnh mặt lưu vào `ket-qua/issue/bai3_diep_<ma_clip>_f<frame>.png`.
   - **Nhóm B — 50% cờ OMS mức `cao` được giao** (nhóm Bài 1 & Bài 4): Chạy `.\.venv\Scripts\python.exe src/xem.py oms lo/CAB-B01 <image_id>`, kiểm kỹ các ngoại lệ hợp lệ (trẻ trong `child_seat`, người lớn bế trẻ, khoanh tay cổ tay bắt chéo), cắt vùng ghế/người lưu vào `ket-qua/issue/oms_diep_img<image_id>_ann<id>.png`.
3. Ghi toàn bộ kết quả xác nhận vào file nháp **`ket-qua/_nhap_issue_diep.csv`** (đúng 11 cột của [`mau/issue_list.csv`](../mau/issue_list.csv), mã tạm `D-01`, `D-02`...).
4. **Kiểm tay ngoài cờ**: Chọn **3 ảnh OMS không bị cờ nào** trong `lo/CAB-B01` (khác với 3 ảnh của Bảo), mở bằng `xem.py oms` kiểm tra lỗi lọt và báo kết quả cho Bảo điền `group_report.md`.
5. Tạo báo cáo cá nhân tại **`report/team/2A202603057_NguyenTuanDiep.md`** theo [`mau/bao_cao_ca_nhan.md`](../mau/bao_cao_ca_nhan.md).
6. Commit `ket-qua/_nhap_issue_diep.csv`, `ket-qua/issue/*_diep_*.png`, `report/team/2A202603057_NguyenTuanDiep.md` và push nhánh `qc/issue-diep`.

---

## Giai đoạn 4. `⛔ ĐIỂM ĐỢI CUỐI` Họp chốt lô & Nộp LMS cá nhân

1. Họp nhanh 10 phút với nhóm chốt quyết định `Release / Hold / Rework` trong `group_report.md`.
2. **Đợi Bảo nhắn "ĐÃ CHỐT FORK"**, tự lên LMS cá nhân nộp:
   - **URL fork public** của nhóm.
   - File riêng **`local/tu_cham_2A202603057.csv`** vào mục nộp Ô 5.
