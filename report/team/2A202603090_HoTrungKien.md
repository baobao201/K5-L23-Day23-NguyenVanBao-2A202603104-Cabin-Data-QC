# Báo cáo cá nhân · Day 23

- **MSSV**: `2A202603090`
- **Họ và tên**: Hồ Trung Kiên (`@TrungKien0905`)
- **Tên nhóm**: Sói cô độc (L2)

## Phần việc và bằng chứng

1. **Cài đặt module QC Hồ sơ (`src/qc_hoso.py`)**:
   - Hoàn thành đủ 4 hàm theo đúng bảng mã quy tắc (`docs/ma-quy-tac.md`): `hoso_danh_tinh_chuan`, `todo1_hoso_phieu`, `todo2_hoso_chia_tap_ma_tran`, và phần điểm cộng `tuychon_danh_tinh_nang_cao` (+2,5đ).
   - Bật `DA_LAM_DANH_TINH = True` và `DA_LAM_TODO1 = True` để thay thế hai checker cơ bản trong `src/kiem_cabin.py`, loại bỏ hoàn toàn cờ nhầm trên bẫy `"GPS tắt"` và các dòng `source=synth`.
   - **Kiểm chứng trên lô luyện `luyen/CAB-L01`** bằng `src/cham_report.py`: đạt **100% Recall** toàn bộ loại lỗi `hoso` (`ten_that: 1/1`, `gps: 1/1`, `thieu_phieu: 1/1`, `phieu_da_rut: 1/1`, `phieu_thieu_muc: 1/1`, `synth_trong_test: 2/2`, `ro_ri_nguoi: 1/1`, `o_thieu: 3/3`) và **0 cờ nhầm** (`gps_bay: 0`, `synth_khong_phieu: 0`).
   - **Chạy trên lô chấm `lo/CAB-B01`**: phát hiện **29 cờ `hoso`** (26 cờ bắt buộc + 3 cờ danh tính nâng cao gồm `danh_tinh_ten_nang_cao`, `danh_tinh_gps_nang_cao`, `danh_tinh_bien_so`).

2. **Quy tắc nhờ trợ lý AI (`ket-qua/prompt_ai.md`)**:
   - Soạn prompt đủ 4 phần (Dữ liệu vào, Quy tắc bám guideline Ô 2, Kết quả ra 7 cột CSV, Ràng buộc thư viện chuẩn & bảo mật không dán ảnh/PII thật) cho hàm `todo1_hoso_phieu`.
   - Kiểm thử thực tế trên 5 ca SAI cố ý (ra đủ **5/5 cờ**) và 5 ca ĐÚNG hợp lệ (ra **0/5 cờ**), kèm phân tích 3 lỗi đã sửa từ bản nháp AI (`"synth"` vs `"synthetic"`, gom đủ lý do phiếu không hợp lệ, chuẩn hóa `.strip()`).

3. **Xác nhận cờ Hồ sơ trên `lo/CAB-B01` (`ket-qua/_nhap_issue_kien.csv`)**:
   - Đối chiếu trực tiếp trên `manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv`, `nguoi_tham_gia.csv`, `muc_tieu.json` và ghi **14 issue (`H-01` đến `H-14`)** phủ toàn bộ 11 mã quy tắc `hoso` phát sinh trên `CAB-B01`, bao gồm cả 3 nhóm nguyên nhân của `phieu_khong_hop_le` (`C021` đã rút đồng ý — 5 clip; `C026` thiếu tick `rut_lai` — 5 clip; `C045` do nhân viên tick sẵn — 4 clip) và 3 ca danh tính nâng cao (`tran.thi.binh_dms03.mp4`, `cab_2078.mp4`, `cab_2276.mp4`).

4. **Kiểm tay mẫu ngoài cờ (gửi Lead tổng hợp Ô 4 `report/team/group_report.md`)**:
   - Chọn ngẫu nhiên **10 dòng không bị gắn cờ** trong `lo/CAB-B01/hoso/manifest.csv`, đối chiếu chéo `phieu_dong_y.csv` và `chia_tap.csv`:
     - `cab_2019.mp4` (`P036`, `real`, `test`, `C036` hợp lệ, `ghi_chu='GPS tắt khi thu'` — bẫy hợp lệ, không lộ tọa độ)
     - `cab_1001.mp4` (`P011`, `real`, `train`, `C011` hợp lệ)
     - `cab_2040.mp4` (`P020`, `real`, `test`, `C020` hợp lệ)
     - `cab_2080.mp4` (`P007`, `real`, `train`, `C007` hợp lệ)
     - `cab_2120.mp4` (`P006`, `real`, `train`, `C006` hợp lệ)
     - `cab_2159.mp4` (`P006`, `real`, `train`, `C006` hợp lệ)
     - `cab_2197.mp4` (`P024`, `real`, `train`, `C024` hợp lệ)
     - `cab_2240.mp4` (`P006`, `real`, `train`, `C006` hợp lệ)
     - `cab_2286.mp4` (`P056`, `real`, `train`, `C056` hợp lệ)
     - `syn_0019.png` (`SYN-0019`, `synth`, `train`, không cần phiếu)
   - Kết quả kiểm tay ngoài cờ: **10/10 dòng hợp lệ (0 lỗi bị bỏ lọt)**.

## Điều rút ra

- **Cờ dễ gây nhầm lẫn cần phân biệt bằng quy tắc chặt + kiểm tay**: Ở `CAB-B01`, dòng `cab_2019.mp4` có `ghi_chu="GPS tắt khi thu"` sẽ bị checker cơ bản gắn cờ nhầm nếu chỉ dò từ khóa `GPS`, trong khi thực tế không chứa tọa độ nên là ca hợp lệ. Tương tự, 54 dòng `source=synth` không có `consent_id` là hoàn toàn hợp lệ; chỉ khi kiểm tra đủ điều kiện nguồn dữ liệu và cấu trúc tọa độ mới giữ được Precision cao mà không làm nhiễu hàng đợi QC.
- **Giới hạn & rủi ro có thể bỏ lọt ở quy tắc danh tính nâng cao**: Regex `danh_tinh_ten_nang_cao` dựa trên danh sách họ Việt phổ biến và ký tự phân tách (`.`, `_`, `-`), nên có thể bỏ lọt tên người dùng họ hiếm, biệt danh, tên viết liền không phân tách (`tranthibinh.mp4`), hoặc thông tin định danh (PII/GPS) nhúng trong metadata EXIF của tệp ảnh/video gốc mà script đọc CSV không truy cập tới. Để giảm rủi ro, cần kết hợp quy ước đặt tên bắt buộc ngay từ khâu thu dữ liệu (`Pxxx_...`) và chạy bước bóc sạch EXIF/metadata tự động trước khi nhập lô.
