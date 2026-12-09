# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Nguyễn Văn Bảo (Lead · 2A202603104) & Nhóm Sói cô độc (L2)   Ngày: 2026-12-09   Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

## 1. Máy quét gì
| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---|---|---|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest (kèm phiếu, chia tập, ma trận) | 29 | 26 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2.880 frame (11 sự kiện) | 22 | 16 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 nhãn (96 pose) | 18 | 9 |
| **Tổng cộng** | **354 dòng · 8 clip · 40 ảnh** | **69** | **51** |

*(Phân bổ theo mức độ trên `ket-qua/report_CAB-B01.csv`: 51 cờ mức `cao`, 13 cờ mức `tb`, 5 cờ mức `thap`.)*

## 2. Người xem gì
- **Đã mở ảnh/video/bảng hồ sơ**: **43 cờ** (`I-001` → `I-043` trong [`ket-qua/issue_list.csv`](../../ket-qua/issue_list.csv)). Cách chọn: kiểm **100% (9/9) cờ OMS mức `cao`**, cộng thêm 6 cờ OMS mức `tb`/`thap` (`pose_thieu_scope`, `ghe_tre_lech`, `belt_khong_can_cu`, `seat_theo_hong`, và 2 cờ đối chứng `ghe_tre_khong_tre`), **14 cờ DMS** (bao phủ sự kiện, `ear_vs_nhan`, `mar_vs_nhan` và toàn bộ quy tắc Bài 3), và **14 cờ Hồ sơ** (bao phủ đủ 11 mã quy tắc từ danh tính, phiếu đồng ý, chia tập đến ma trận phủ).
- **Trong số 43 cờ đã mở**: **42 lỗi thật** (`loi_that`), **1 hợp lệ** (`hop_le`: ca `I-011` ở `img=37` ghế trẻ em S4 trống thật) → **precision ước lượng trên mẫu đã mở = 97,7% (42/43)**. *(Lưu ý thêm: 3 cờ `ghe_tre_khong_tre` mức `thap` còn lại chưa đưa vào danh sách rút gọn tại `img=10`, `img=18`, `img=39` thực chất cũng là ghế trẻ em trống; nếu tính đủ cả 69 cờ thì precision toàn cục của script đạt khoảng ~94%.)*
- **Mẫu kiểm tay ngoài cờ** (mục KHÔNG bị cờ ở phần tương ứng): **18 mục** gồm:
  - *Hồ sơ (10 dòng `manifest.csv` không bị cờ, Kiên kiểm)*: `cab_2019.mp4` (`P036`, có chữ `"GPS tắt khi thu"` không chứa tọa độ — hợp lệ), `cab_1001.mp4`, `cab_2040.mp4`, `cab_2080.mp4`, `cab_2120.mp4`, `cab_2159.mp4`, `cab_2197.mp4`, `cab_2240.mp4`, `cab_2286.mp4`, `syn_0019.png` (`synth`, không cần phiếu) → **0 lỗi lọt**.
  - *DMS Sự kiện/EAR/MAR (2 clip không cờ ở mảng kiểm tra, 6 frame đối chứng, Khanh kiểm)*: `cab_1005` (frame 30, 210, 320) và `cab_1006` (frame 40, 180, 310) → **0 lỗi lọt về nhãn frame/sự kiện** *(phát hiện thiếu `longmayphai` ở `cab_1006` frame 20–80 khi soi bảng điểm đã được module Bài 3 của Điệp tự động gắn cờ và xác nhận tại `I-026`, không bị lọt khỏi report nhóm)*.
  - *OMS (6 ảnh không có bất kỳ cờ OMS nào, Bảo & Điệp kiểm)*: `img=6` (`item` S4), `img=7` (người lớn bế trẻ hợp lệ S3), `img=22` (mặt nạ S2 đã khoét đúng quanh tay), `img=24` (khoanh tay bắt chéo cổ tay hợp lệ), `img=25` (hai ghế trẻ em S3/S5 gắn đủ `child` + `can_review=true`), `img=29` (`scope=UNCERTAIN_SCOPE` hợp lệ) → **0 lỗi lọt**.
  - **Ước lượng lỗi lọt**: **0/18 mục mẫu** ngoài cờ bị sót khỏi hệ thống (cận trên tỷ lệ lọt ước lượng `< 5,6%`).

## 3. Rủi ro đã biết (nói thật phần còn lọt)
- **Loại lỗi script không thấy được**:
  - *OMS*: box ôm lỏng hoặc cắt lệch biên đối tượng; bỏ sót hoàn toàn nhãn `item` hoặc cặp người/ghế nếu annotator không vẽ bất kỳ box nào; sai thuộc tính `occluded` của box.
  - *DMS & Bài 3*: trượt điểm landmark chậm qua nhiều frame liên tiếp (mỗi bước `< 10%` bề rộng mặt); ranh giới `start/end` sự kiện lệch nhẹ 1–3 frame vẫn đạt ngưỡng phủ 50%; camera `taplo` gắn nhầm `head=up` có thể che lọt lỗi `thu_tu_doc`.
  - *Hồ sơ*: tên thật dùng họ hiếm hoặc viết liền không dấu phân tách (vd: `tranthibinh.mp4`), hoặc tọa độ GPS/PII nằm trong metadata EXIF của tệp video/ảnh gốc thay vì nằm trong bảng CSV.
- **Quy tắc còn báo nhầm nhiều / cần người mở ảnh quyết**:
  - `ghe_tre_khong_tre` (5 cờ mức `thap` trên `CAB-B01`): script chỉ thấy `child_seat` không có `person child` đi kèm nên báo cả ca thiếu nhãn trẻ (`I-010`, `img=36`) lẫn ca ghế trống thật (`I-011`, `img=37` và `img=10, 18, 39`). Giải pháp: giữ ở mức `thap` làm hàng chờ kiểm tay bắt buộc.
  - `ear_vs_nhan`: cùng một cờ EAR thấp khi `eye=open` nhưng phải mở video mới tách được lỗi điểm Bài 3 (`I-021`, `cab_1003` mắt vẫn mở) khỏi lỗi gán sai nhãn `eye` (`I-022`, `cab_1004` mắt nhắm thật).
  - `lech_kich_ban`: dễ bị báo kéo theo khi `events.csv` mắc lỗi cấu trúc (đảo ngược `end < start` như `I-016` hoặc hai sự kiện chồng nhau `I-020`), nên cần sửa bảng sự kiện trước khi chốt lại kịch bản.

## 4. Quyết định lô: Rework
- **Quyết định**: **Rework** (Tạm giữ lô `CAB-B01`, chưa đạt chuẩn bàn giao; trả về xử lý toàn bộ lỗi pháp lý, chia tập và sửa nhãn trước khi đánh giá lại).
- **Lý do (dẫn mã issue)**:
  1. *Vi phạm pháp lý, đồng ý và ẩn danh (Ô 2 — không thể Release)*: 5 clip của `P021` vẫn còn trong lô dù đã rút đồng ý (`I-035`, `C021`), 11 clip khác thiếu hoặc lỗi phiếu đồng ý như thiếu tick `rut_lai`, nhân viên tick sẵn, gán sai người (`I-032`, `I-033`, `I-034`, `I-036`, `I-037`), và 5 ca lộ danh tính/GPS/biển số (`I-030`, `I-031`, `I-041`, `I-042`, `I-043`).
  2. *Sai phạm chia tập & thiếu độ phủ dữ liệu (Ô 1, Ô 3)*: 3 ảnh synthetic lọt vào `test` (`I-038`), rò rỉ người `P002` giữa `train` và `test` (`I-039`), và thiếu dữ liệu thực tế ở ma trận phủ, đặc biệt ô `khau_trang|nang_gat` = 0/10 clip thật (`I-040`).
  3. *Lỗi nhãn nghiêm trọng trên toàn bộ 9/9 cờ OMS mức cao & 14 ca DMS/Bài 3*: thiếu mặt nạ dây chéo (`I-001`), mặt nạ trùng (`I-002`), mặt nạ phủ cổ tay (`I-003`), pose `occ_va_out`/`thieu_pose`/`pose_dao_lr` (`I-004`, `I-005`, `I-015`), trùng ghế (`I-012`), trẻ ở ghế lái (`I-013`), thiếu thuộc tính `belt` (`I-014`), bỏ sót box trẻ trong ghế trẻ em (`I-010`), sai vị trí ghế/đoán dây (`I-006`–`I-009`), cùng 14 lỗi sự kiện, EAR, MAR và landmark 50 điểm (`I-016`–`I-029`).
- **Việc phải xong trước khi gửi khách**:
  1. Xóa ngay 5 clip + nhãn của `P021` (`I-035`), tạm giữ các clip thiếu/lỗi phiếu (`I-032`–`I-034`, `I-036`–`I-037`) cho tới khi thu đủ phiếu hợp lệ, ẩn danh tên tệp và xóa sạch GPS/biển số (`I-030`, `I-031`, `I-041`–`I-043`).
  2. Đưa 3 ảnh synthetic ra khỏi `test` (`I-038`), gom toàn bộ clip của `P002` về một tập (`I-039`), và lên kế hoạch thu bổ sung các ô thiếu trên ma trận phủ (`I-040`).
  3. Sửa toàn bộ nhãn OMS (`I-001`–`I-010`, `I-012`–`I-015`) và DMS/Bài 3 (`I-016`–`I-029`) theo đúng guideline Day 21–22.
  4. Chạy lại `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv` và xác nhận còn **0 lỗi pháp lý/ẩn danh/rò rỉ tập** và **0 cờ mức `cao`** tồn đọng trước khi đổi quyết định sang `Release`.
