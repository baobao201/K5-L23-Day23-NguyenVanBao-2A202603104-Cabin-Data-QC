# Guideline Thành viên 1: Nguyễn Văn Bảo (`@baobao201` · `2A202603104`)

- **Vai trò**: Team Lead & Phụ trách OMS (`src/qc_oms.py` — TODO-6, TODO-7, OMS nâng cao)
- **Kiểm chéo cho**: Hồ Trung Kiên (`src/qc_hoso.py` & `ket-qua/prompt_ai.md`)
- **Người kiểm chéo bài của bạn**: Nguyễn Tuấn Điệp

---

## Bước 0. Chuẩn hóa Fork Public & Mời thành viên (Làm đầu tiên)

> Khung `TEAM.md`, `src/kiem_cabin.py` và 4 file `src/qc_*.py` đã được khởi tạo sẵn trong repo. Bạn chỉ cần kiểm tra GitHub, cài môi trường và push lên `main`.

1. **Kiểm tra Fork Public & Collaborators trên GitHub**:
   - Đảm bảo repo đang ở chế độ **Public**. Kiểm tra quy định tên repo của lớp theo [`SUBMISSION.md`](../SUBMISSION.md): `K5-<Level>-DAY23-<TenNhom>-CabinDataQC` (ví dụ `K5-L3-DAY23-N01-CabinDataQC`), cập nhật lại dòng `Tên nhóm`, `Level/lớp`, `URL fork public` trong [`TEAM.md`](../TEAM.md) nếu cần.
   - Vào **Settings → Collaborators → Add people**, mời đủ 3 thành viên:
     - `@TrungKien0905` (Hồ Trung Kiên)
     - `@o0DzeroK0o` (Vũ Duy Khanh)
     - `@diepnguyentuan` (Nguyễn Tuấn Điệp)
2. **Cài môi trường local tại thư mục gốc**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt opencv-python
   ```
3. **Tạo sẵn file tự chấm cá nhân Ô 5** (nằm trong `local/`, Git sẽ tự bỏ qua):
   ```powershell
   New-Item -ItemType Directory -Force -Path local
   Copy-Item mau/tu_cham.csv local/tu_cham_2A202603104.csv
   ```
4. **Push khung ban đầu lên `main`** và gửi link HTTPS fork vào nhóm chat để 3 bạn clone/pull:
   ```powershell
   git add TEAM.md src/kiem_cabin.py src/qc_hoso.py src/qc_dms.py src/qc_bai3.py src/qc_oms.py guidelines/
   git commit -m "chore: init modular QC files, TEAM.md and team guidelines"
   git push origin main
   ```

---

## Giai đoạn 1. `[LÀM SONG SONG]` Code [`src/qc_oms.py`](../src/qc_oms.py)

1. **Tạo nhánh làm việc riêng**:
   ```powershell
   git checkout -b feat/oms-bao
   ```
2. **Mở [`src/qc_oms.py`](../src/qc_oms.py)** (chỉ sửa duy nhất file này, KHÔNG sửa `src/kiem_cabin.py`). Dùng kích thước ảnh `(w, h)` lấy từ `L["coco"]["images"]` theo `image_id` (mặc định `1280 x 800`) và hàm `ve_mask_seatbelt(ann, w, h)` đã tạo sẵn.
3. **Cài đặt chi tiết 3 hàm** (mọi cờ đặt `phan="oms"`, `doi_tuong=img_id`):
   - **`todo6_bai2_mat_na(L, flag)`** (`muc="cao"`, `bai="Bài 2"`):
     - `thieu_mat_na` (`vi_tri=f"ann={p['id']}"`): Với mỗi `person` có `belt == "fastened"`, kiểm tra ghế `seat` đó có `seatbelt` `part == "diagonal"` không (hoặc có mặt nạ `diagonal` nào giao với bbox `person`). **Bẫy quan trọng**: Nếu cả hai vai pose `6` và `7` của `p["id"]` đều **không Visible** (`x == ""` hoặc `occluded == "1"` hoặc `outside == "1"`), thì **bỏ qua** không bắn `thieu_mat_na` (để nhường cho quy tắc `belt_khong_can_cu` ở phần nâng cao).
     - `mat_na_phu_tay` (`vi_tri=f"ann={sb['id']};{p['id']}"`): Với mỗi `seatbelt` có `part == "diagonal"`, vẽ mặt nạ boolean `mask = ve_mask_seatbelt(sb, w, h)`. Kiểm tra điểm cổ tay pose `10` và `11` của `person` (nếu Visible: `x != "" and occluded == "0" and outside == "0"`): làm tròn tọa độ `(ix, iy)` kẹp trong `[0, w-1] × [0, h-1]`; nếu `mask[iy, ix]` là `True` → gắn cờ `mat_na_phu_tay`.
     - `mat_na_trung` (`vi_tri=f"ann={sb1['id']};{sb2['id']}"`): Với mọi cặp 2 `seatbelt` trong cùng ảnh, tính `giao = np.logical_and(m1, m2).sum()`, `nho = min(m1.sum(), m2.sum())`. Nếu `nho > 0 and giao / nho > 0.30` → gắn cờ `mat_na_trung`.
   - **`todo7_bai4_pose(L, flag)`** (`vi_tri=f"ann={p['id']}"`, `bai="Bài 4"`):
     - Lấy `pts = L["pose"].get(p["id"], {})` cho từng `person` annotation `p`.
     - `thieu_pose` (`muc="cao"`): `not pts` hoặc không có điểm nào có `x != "" and outside == "0"`.
     - `pose_occ_out` (`muc="cao"`): Tồn tại điểm có `r["occluded"] == "1" and r["outside"] == "1"`.
     - `pose_thieu_scope` (`muc="tb"`): Đếm số điểm Visible (`x != "" and occluded == "0" and outside == "0"`). Kiểm tra còn mốc đầu `MOC_DAU = [1, 2, 3, 4, 5]` (`x != "" and outside == "0"`). Nếu `0 < so_visible < NGUONG_POSE_VISIBLE` (6), còn mốc đầu, và `scope != "UNCERTAIN_SCOPE"` → gắn cờ `pose_thieu_scope`.
     - `pose_dao_lr` (`muc="cao"`): Kiểm cặp vai `(6, 7)` và cặp hông `(12, 13)` khi cả 2 điểm có `x != "" and outside == "0"`. Vì `L` (số lẻ `7`, `13`) nằm bên trái ảnh nên nếu `x(7) >= x(6)` hoặc `x(13) >= x(12)` → gắn cờ `pose_dao_lr`. *(Tuyệt đối KHÔNG kiểm cổ tay 10/11 vì khoanh tay hợp lệ).*
   - **`tuychon_oms_nang_cao(L, flag)`** (+2.5 điểm cộng):
     - `seat_theo_hong` (`muc="tb"`, `bai="Bài 1 × Bài 4"`, `vi_tri=f"ann={p['id']}"`): Nếu pose `12` và `13` đều có tọa độ (`outside == "0"`), tính trung điểm `(mx, my)`. Kiểm tra xem `(mx, my)` rơi vào vùng ghế nào trong `L["vung_ghe"]`; nếu rơi vào `ghe_dung != p["attributes"].get("seat")` → gắn cờ `seat_theo_hong`.
     - `belt_khong_can_cu` (`muc="tb"`, `bai="Bài 1"`, `vi_tri=f"ann={p['id']}"`): `belt == "fastened"` nhưng cả hai vai `6, 7` đều không Visible và trên ghế đó không có mặt nạ `seatbelt` → gắn cờ `belt_khong_can_cu`.
     - `ghe_tre_lech` (`muc="tb"`, `bai="Bài 1"`, `vi_tri=f"ann={cs['id']};{p['id']}"`): `person` có tâm nằm trong bbox `child_seat` (`cs`) nhưng `p["attributes"].get("seat") != cs["attributes"].get("seat")`.
     - `ghe_tre_khong_tre` (`muc="thap"`, `bai="Bài 1"`, `vi_tri=f"ann={cs['id']}"`): `child_seat` không có `person` `age == "child"` cùng `seat` (và không có `person` nằm trong bbox `cs`). Mức `thap` để người kiểm mở ảnh.
4. **Tự test trên lô luyện `CAB-L01`**:
   ```powershell
   .\.venv\Scripts\python.exe src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
   .\.venv\Scripts\python.exe src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
   ```
   Đảm bảo các quy tắc `oms` bắt đủ lỗi và **0 cờ nhầm** ở `be_tre_hop_le`, `ghe_tre_co_tre_hop_le`, `co_tay_bat_cheo_hop_le`, `che_nhung_thay_day_hop_le`.
5. Điền 6 dòng tự chấm vào `local/tu_cham_2A202603104.csv`.
6. Push `feat/oms-bao` lên GitHub để Điệp review; đồng thời bạn review nhánh `feat/hoso-kien` + `ket-qua/prompt_ai.md` của Kiên.

---

## Giai đoạn 2. `⛔ ĐIỂM ĐỒNG BỘ 1` Tích hợp 4 nhánh & Sinh `ket-qua/report_CAB-B01.csv`

*(Đợi Kiên, Khanh, Điệp push xong cả 3 nhánh Giai đoạn 1)*

1. Merge lần lượt `feat/hoso-kien`, `feat/dms-khanh`, `feat/bai3-diep`, `feat/oms-bao` vào `main`.
2. Chạy kiểm thử và chấm tổng trên lô luyện:
   ```powershell
   .\.venv\Scripts\python.exe -m unittest discover -s tests -v
   .\.venv\Scripts\python.exe src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
   .\.venv\Scripts\python.exe src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
   ```
   - Xác nhận phần **Bắt buộc** đạt `Recall >= 85%`, `Precision >= 75%` (**40/40 điểm**).
3. Chạy sinh report chính thức của lô chấm `CAB-B01`:
   ```powershell
   .\.venv\Scripts\python.exe src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
   ```
4. Lọc tất cả cờ `oms` có `muc == "cao"` trong `ket-qua/report_CAB-B01.csv`, chia đôi:
   - **Phần của Bảo**: Tất cả cờ Bài 2 (`thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`) + thêm cờ Bài 1/4 cho đủ 50% tổng số cờ OMS mức `cao` + 2 cờ OMS nâng cao.
   - **Phần của Điệp**: 50% cờ OMS mức `cao` còn lại (Bài 1 & Bài 4).
5. Push `ket-qua/report_CAB-B01.csv` lên `main` và nhắn nhóm chat danh sách cờ đã chia để mọi người bắt đầu Giai đoạn 3.

---

## Giai đoạn 3. `[LÀM SONG SONG]` Kiểm cờ OMS, Cắt ảnh & Báo cáo cá nhân

1. Tạo nhánh `qc/issue-bao` từ `main`. Tạo thư mục `ket-qua/issue/`.
2. Chạy `src/xem.py oms lo/CAB-B01 <image_id>` cho từng cờ được chia:
   - Quan sát ảnh `xem_oms_<image_id>.png` để kết luận `loi_that` hay `hop_le`.
   - Cắt vùng ghế/người liên quan lưu vào `ket-qua/issue/oms_bao_img<image_id>_ann<id>.png`.
3. Ghi các dòng đã xác nhận vào file nháp **`ket-qua/_nhap_issue_bao.csv`** (đúng 11 cột của [`mau/issue_list.csv`](../mau/issue_list.csv), mã tạm `B-01`, `B-02`...).
4. **Kiểm tay ngoài cờ**: Chọn **3 ảnh OMS không bị cờ nào** trong `lo/CAB-B01`, mở bằng `xem.py oms` để kiểm tra lỗi lọt (box lỏng, item sót...) và ghi lại số liệu.
5. Tạo báo cáo cá nhân tại **`report/team/2A202603104_NguyenVanBao.md`** theo [`mau/bao_cao_ca_nhan.md`](../mau/bao_cao_ca_nhan.md).
6. Commit `ket-qua/_nhap_issue_bao.csv`, `ket-qua/issue/oms_bao_*.png`, `report/team/2A202603104_NguyenVanBao.md` lên nhánh `qc/issue-bao`.

---

## Giai đoạn 4. `⛔ ĐIỂM ĐỒNG BỘ 2` Gộp hồ sơ, Điền Ô 4 & Chốt Fork

*(Đợi Kiên, Khanh, Điệp push xong 3 nhánh `qc/issue-*`)*

1. Merge 4 nhánh `qc/issue-*` vào `main`.
2. **Gộp `ket-qua/issue_list.csv`**:
   - Ghép nội dung từ 4 file `ket-qua/_nhap_issue_*.csv` vào `ket-qua/issue_list.csv`.
   - **Xóa 2 dòng ví dụ mẫu** (`vi_du.png`, `clip_vi_du.mp4`), đánh lại `ma_issue` liên tục `I-001`, `I-002`, ...
   - **Xóa sạch 4 file nháp** `ket-qua/_nhap_issue_*.csv`.
   - Kiểm tra: Tổng số dòng **≥ 20**, đủ **100% cờ OMS mức `cao`**, mọi ảnh trong cột `anh_cat_hoac_toa_do` đều tồn tại trong `ket-qua/issue/`.
3. **Điền Ô 4 vào [`report/team/group_report.md`](../report/team/group_report.md)** (20 điểm):
   - Khớp chính xác số liệu dòng/clip/ảnh/cờ từ `ket-qua/report_CAB-B01.csv`.
   - Tổng hợp số liệu kiểm tay trong cờ (`loi_that` / `hop_le` → precision ước lượng) và ngoài cờ (3+3 ảnh OMS + 2 clip DMS + 10 dòng Hồ sơ).
   - Nêu rõ rủi ro bỏ lọt & quy tắc dễ cờ nhầm.
   - Họp nhóm 10 phút chốt quyết định `Release` / `Hold` / `Rework` kèm mã `I-xxx`.
4. **Chạy lại lệnh chốt cuối cùng** theo [`SUBMISSION.md`](../SUBMISSION.md):
   ```powershell
   .\.venv\Scripts\python.exe src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
   .\.venv\Scripts\python.exe -m unittest discover -s tests -v
   Remove-Item r_luyen.csv -ErrorAction SilentlyContinue
   git status --short
   ```
   Đảm bảo `git status --short` sạch sẽ, dữ liệu trong `lo/` và `luyen/` không bị chạm tới, rồi commit và push `main`.
5. Nhắn nhóm **"ĐÃ CHỐT FORK — ANH EM NỘP LMS!"**.
6. Tự nộp **URL fork public** + file **`local/tu_cham_2A202603104.csv`** lên LMS cá nhân của bạn.
