# Hướng dẫn làm việc nhóm · Day 23 (Cabin Data QC)

Thư mục này chứa phân công chi tiết và hướng dẫn từng bước cho cả 4 thành viên. Khung code trong `src/` đã được tách thành **4 module độc lập** để cả nhóm code và kiểm cờ **song song tối đa mà không bị xung đột Git (merge conflict)**.

## 1. Danh sách thành viên & Guideline riêng

| Thành viên | Vai trò | File code phụ trách | Guideline chi tiết |
|---|---|---|---|
| **1. Nguyễn Văn Bảo** (`@baobao201` · `2A202603104`) | **Team Lead** & OMS | [`src/qc_oms.py`](../src/qc_oms.py) + [`src/kiem_cabin.py`](../src/kiem_cabin.py) | [01_NguyenVanBao_Lead_OMS.md](01_NguyenVanBao_Lead_OMS.md) |
| **2. Hồ Trung Kiên** (`@TrungKien0905` · `2A202603090`) | Hồ sơ (Ô 1–3) & Prompt AI | [`src/qc_hoso.py`](../src/qc_hoso.py) + `ket-qua/prompt_ai.md` | [02_HoTrungKien_Hoso_PromptAI.md](02_HoTrungKien_Hoso_PromptAI.md) |
| **3. Vũ Duy Khanh** (`@o0DzeroK0o` · `2A202603142`) | DMS Sự kiện, EAR & MAR | [`src/qc_dms.py`](../src/qc_dms.py) | [03_VuDuyKhanh_DMS_EAR_MAR.md](03_VuDuyKhanh_DMS_EAR_MAR.md) |
| **4. Nguyễn Tuấn Điệp** (`@diepnguyentuan` · `2A202603057`) | Bài 3 Landmark 50 & Đồng kiểm OMS | [`src/qc_bai3.py`](../src/qc_bai3.py) | [04_NguyenTuanDiep_Bai3_OMS.md](04_NguyenTuanDiep_Bai3_OMS.md) |

---

## 2. Sơ đồ tiến độ 4 giai đoạn (Song song vs Điểm đợi)

- **🟢 Giai đoạn 0 — Setup (10–15 phút đầu)**:
  - **Bảo**: Kiểm tra fork public, mời 3 collaborators, push khung ban đầu lên `main`.
  - **Kiên, Khanh, Điệp *(làm song song ngay khi clone)***: Tạo `.venv`, cài `requirements.txt` + `opencv-python`, đọc [`src/cabin_chuan.py`](../src/cabin_chuan.py) & [`docs/ma-quy-tac.md`](../docs/ma-quy-tac.md), tạo sẵn file Ô 5 tại `local/tu_cham_<MSSV>.csv`.
- **🟢 Giai đoạn 1 — Code & Prompt AI (`[LÀM SONG SONG 100%]`)**:
  - Mỗi người làm trên **1 nhánh Git riêng** và chỉ sửa file `src/qc_*.py` của mình (tuyệt đối **không** sửa `src/kiem_cabin.py`):
    - Bảo: `feat/oms-bao` → `src/qc_oms.py`
    - Kiên: `feat/hoso-kien` → `src/qc_hoso.py` + `ket-qua/prompt_ai.md` (10 điểm)
    - Khanh: `feat/dms-khanh` → `src/qc_dms.py`
    - Điệp: `feat/bai3-diep` → `src/qc_bai3.py`
  - Tự test liên tục bằng `cham_report.py` trên `luyen/CAB-L01`.
  - Vòng review chéo PR: **Bảo ↔ Kiên**, **Kiên → Khanh**, **Khanh → Điệp**, **Điệp → Bảo**.
- **⛔ ĐIỂM ĐỒNG BỘ 1 — Giai đoạn 2 (ĐỢI LEAD CHỐT REPORT)**:
  - **Bảo** merge cả 4 nhánh vào `main`, chạy `unittest` + `cham_report.py` trên `luyen/CAB-L01` (đạt Recall bắt buộc ≥ 85%, Precision bắt buộc ≥ 75% → 40/40đ), rồi chạy sinh **`ket-qua/report_CAB-B01.csv` chính thức** và chia đôi cờ OMS mức `cao` cho Bảo & Điệp.
  - ⚠️ **Kiên, Khanh, Điệp BẮT BUỘC ĐỢI** Bảo báo đã push `ket-qua/report_CAB-B01.csv` lên `main` rồi mới bắt đầu Giai đoạn 3 (để số liệu `issue_list.csv` khớp 100% với report tái tạo cuối cùng).
- **🟢 Giai đoạn 3 — Xác nhận cờ, Cắt ảnh & Báo cáo cá nhân (`[LÀM SONG SONG 100%]`)**:
  - Tạo 4 nhánh mới: `qc/issue-bao`, `qc/issue-kien`, `qc/issue-khanh`, `qc/issue-diep`.
  - Lưu ảnh bằng chứng vào `ket-qua/issue/` với **tiền tố tên người** (`oms_bao_*.png`, `dms_khanh_*.png`, `bai3_diep_*.png`, `oms_diep_*.png`).
  - Ghi dòng issue vào **4 file nháp riêng**: `ket-qua/_nhap_issue_bao.csv`, `_nhap_issue_kien.csv`, `_nhap_issue_khanh.csv`, `_nhap_issue_diep.csv`.
  - Kiểm tay mẫu **ngoài cờ** (10 dòng Hồ sơ + 2 clip DMS + 6 ảnh OMS = 18 mục) và gửi số liệu cho Bảo.
  - Viết báo cáo cá nhân vào `report/team/<MSSV>_<HoTen>.md`.
- **⛔ ĐIỂM ĐỒNG BỘ 2 — Giai đoạn 4 (GỘP HỒ SƠ & NỘP LMS)**:
  - **Bảo** merge 4 nhánh `qc/issue-*`, gộp 4 file `_nhap_issue_*.csv` vào `ket-qua/issue_list.csv` (xóa 2 dòng ví dụ mẫu, đánh lại mã `I-001..`, xóa 4 file `_nhap_issue_*.csv`), điền Ô 4 vào [`report/team/group_report.md`](../report/team/group_report.md).
  - Cả nhóm họp 10 phút chốt quyết định lô (`Release` / `Hold` / `Rework`), Bảo chạy lại `kiem_cabin.py` sinh `ket-qua/report_CAB-B01.csv` lần cuối và push `main`.
  - Sau khi Bảo hô **"ĐÃ CHỐT FORK"**, cả 4 thành viên tự nộp **URL fork public** + file **`local/tu_cham_<MSSV>.csv`** lên LMS cá nhân.

---

## 3. Quy ước Git & 5 "bẫy ngầm" cần tránh

1. **Không tạo file cần push trong `tam/` hay `local/`**: File [`.gitignore`](../.gitignore) chặn `/tam/`, `/local/`, `/xem_*.png`, `/r_luyen.csv`, `/report.csv`, `tu_cham_*.csv`. Chỉ dùng `local/tu_cham_<MSSV>.csv` cho bài nộp riêng Ô 5 trên LMS.
2. **Giá trị `source` trong `manifest.csv` là `"real"` và `"synth"`** (không phải `"synthetic"`).
3. **Bật 2 công tắc trong `src/qc_hoso.py`**: Kiên nhớ đổi `DA_LAM_DANH_TINH = True` và `DA_LAM_TODO1 = True` sau khi viết xong để tự động tắt `hoso_danh_tinh_co_ban` (bị bẫy `"GPS tắt"`) và `hoso_thieu_phieu_co_ban` (cờ nhầm 21 dòng `synth`).
4. **Trong `todo3_dms_su_kien_vs_frame`**: Bắt buộc `continue` bỏ qua các sự kiện có `end < start` hoặc độ dài `< SO_FRAME_TOI_THIEU[ten]` (đã do `dms_bang_su_kien` bắt) để tránh bắn thêm cờ nhầm `su_kien_vs_frame` trên ca chớp mắt ngắn.
5. **Trong `todo6_bai2_mat_na`**: Nếu `person` có `belt=fastened` nhưng cả hai vai (pose 6 và 7) đều không Visible thì bỏ qua `thieu_mat_na` (nhường cho `belt_khong_can_cu` ở phần nâng cao).

---

## 4. Checklist rà soát trước khi nộp LMS

- [ ] Fork ở chế độ **Public**, dữ liệu đầu vào trong `lo/` và `luyen/` giữ nguyên vẹn 100%.
- [ ] [`TEAM.md`](../TEAM.md) điền đủ tên nhóm, lớp, URL fork, MSSV, phần việc và người kiểm chéo.
- [ ] Chạy lại `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv` ở commit cuối cùng.
- [ ] `ket-qua/issue_list.csv` có **≥ 20 cờ đã xác nhận**, chứa **100% cờ OMS mức `cao`**, đã xóa 2 dòng ví dụ mẫu và xóa toàn bộ `_nhap_issue_*.csv`.
- [ ] `ket-qua/prompt_ai.md` đủ 4 phần prompt, có 5 ca sai cố ý (5 cờ) + 5 ca đúng (0 cờ) và nhận xét sửa code.
- [ ] [`report/team/group_report.md`](../report/team/group_report.md) khớp số liệu với `ket-qua/report_CAB-B01.csv`, có mẫu kiểm tay ngoài cờ, rủi ro lọt lỗi và quyết định lô kèm mã `I-xxx`.
- [ ] Đủ 4 báo cáo cá nhân trong `report/team/` (`2A202603104_NguyenVanBao.md`, `2A202603090_HoTrungKien.md`, `2A202603142_VuDuyKhanh.md`, `2A202603057_NguyenTuanDiep.md`).
- [ ] Cả 4 thành viên tự nộp **URL fork public** và **`local/tu_cham_<MSSV>.csv`** trên LMS cá nhân trước hạn.
