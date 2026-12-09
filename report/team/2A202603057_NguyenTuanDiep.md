# Báo cáo cá nhân · Day 23

- MSSV: 2A202603057
- Họ và tên: Nguyễn Tuấn Điệp (`@diepnguyentuan`)
- Tên nhóm: Sói cô độc (L2)

## Phần việc và bằng chứng

Tôi phụ trách phần kiểm tra Bài 3 Facial Landmark 50 trong [src/qc_bai3.py](../../src/qc_bai3.py) (nhánh `feat/bai3-diep`), kiểm chéo nhánh `feat/oms-bao` cho Bảo, xác nhận 10 cờ trên `lo/CAB-B01` và kiểm tay thêm 3 ảnh OMS ngoài cờ.

### 1. Viết và kiểm thử `src/qc_bai3.py`

Trong [src/qc_bai3.py](../../src/qc_bai3.py), tôi hoàn thiện đủ 4 quy tắc bắt buộc của TODO-5 (`trung_point_id`, `thieu_skeleton`, `occ_va_out`, `dao_trai_phai`) và 3 quy tắc điểm cộng của nhóm Vị trí Bài 3 (`diem_ngoai_hop`, `nhay_diem`, `thu_tu_doc`).

Lúc đầu bản code v1 của tôi kiểm `nhay_diem` chỉ so 1 frame với 2 frame sát cạnh nên bị bỏ sót khi thử tự tạo ca nhảy 2 frame liên tiếp, nhảy ở frame đầu/cuối clip, hoặc trường hợp cả skeleton nhảy vượt mép hộp mặt; ngoài ra cũng chưa `.strip()` chuỗi CSV. Sau khi sửa lại bằng cách kết hợp độ lệch tâm skeleton với trung vị độ lệch từng điểm `> 10%` bề rộng mặt (đồng thời loại trừ biên chuyển của đoạn `dao_trai_phai`), các ca biên này đều chạy ổn định mà không bắn nhầm vào `diem_ngoai_hop`.

Kết quả chạy kiểm thử thực tế:
- Unit test sẵn có của repo (`tests/test_qc.py`): 8/8 pass.
- Trên lô luyện `luyen/CAB-L01`: riêng phần Bài 3 bắt đủ 5/5 (3/3 bắt buộc và 2/2 điểm cộng), không bị cờ nhầm ở clip đeo khẩu trang `cab_9004`. Chạy trực tiếp trên nhánh `feat/bai3-diep` (khi chưa gộp nhánh OMS của Bảo) đạt 22/26 lỗi bắt buộc (recall 84,6%, precision 95,7%). Khi chạy ghép thử cùng `origin/feat/oms-bao`, toàn bộ 4 module đạt 26/26 bắt buộc (recall 100%, precision 96,3%) và 5/5 điểm cộng (precision điểm cộng 55,6% do còn 2 cờ `lech_kich_ban` và 2 cờ `ghe_tre_khong_tre` ở ảnh ghế trẻ em trống `img=1` và `img=16`).
- Kiểm chéo `origin/feat/oms-bao`: module `src/qc_oms.py` của Bảo bắt đủ phần OMS trên `CAB-L01` (4/4 bắt buộc, 3/3 điểm cộng), tránh được các bẫy hợp lệ và không sửa vào `src/kiem_cabin.py`.

### 2. Xác nhận 10 cờ trên `lo/CAB-B01`

Tôi chạy `src/xem.py` mở xem từng ảnh/frame, đối chiếu lại `face_points.csv`, `frames.csv`, `instances_default.json`, `pose_points.csv` và `so_do_ghe.json`, rồi đưa 10 ca đã xác nhận vào danh sách chung [ket-qua/issue_list.csv](../../ket-qua/issue_list.csv) (`I-012` → `I-015` và `I-024` → `I-029`). Nhóm cờ gồm 6 cờ DMS Bài 3 và 4 cờ OMS mức `cao` còn lại Bảo chuyển sang (ghép với 5 cờ OMS mức `cao` của Bảo là đủ 9/9 cờ OMS mức `cao` của lô). Cả 10 ca sau khi mở ảnh đều là `loi_that`:

| Mã | Đối tượng & vị trí | Quy tắc | Quan sát chính & ảnh cắt |
| --- | --- | --- | --- |
| I-024 | `cab_1002` · 30-60 | `dao_trai_phai` | Frame 45 đảo hẳn hai bên mắt và lông mày: `mean_x` mắt trái 703,1 > mắt phải 592,9 ([ảnh](../../ket-qua/issue/bai3_diep_cab_1002_f45.png)) |
| I-025 | `cab_1005` · 200-209 | `trung_point_id` | Cả 10 frame đều lặp `point_id=20` hai lần trong `F1` và thiếu điểm `21` ([ảnh](../../ket-qua/issue/bai3_diep_cab_1005_f205.png)) |
| I-026 | `cab_1006` · 20-80 | `thieu_skeleton` | Lông mày phải nhìn rõ trên ảnh nhưng vắng đủ 5 điểm 5–9 suốt 61 frame ([ảnh](../../ket-qua/issue/bai3_diep_cab_1006_f50.png)) |
| I-027 | `cab_1006` · 220-230 | `occ_va_out` | Điểm 27 (`matphai`) đánh cả `occluded=1` lẫn `outside=1` dù mắt phải thấy rõ trong khung ([ảnh](../../ket-qua/issue/bai3_diep_cab_1006_f225.png)) |
| I-028 | `cab_1001` · 180-180 | `nhay_diem` | 12 điểm `moingoai` nhảy lệch lên phải khỏi miệng 18,1% bề rộng mặt trong đúng 1 frame ([ảnh](../../ket-qua/issue/bai3_diep_cab_1001_f180.png)) |
| I-029 | `cab_1007` · 90-90 | `diem_ngoai_hop` | Điểm 11 (`songmui`) rơi ra ngoài cạnh phải hộp mặt 78,3 px ([ảnh](../../ket-qua/issue/bai3_diep_cab_1007_f90.png)) |
| I-012 | OMS `img=3` · `ann=15;18` | `trung_ghe` | `#18` ngồi giữa S4 (hông `640,4; 319,1`, dây `#19/#20` cũng ghi S4) nhưng gán nhầm `seat=S5` ([ảnh](../../ket-qua/issue/oms_diep_img3_ann15_18.png)) |
| I-013 | OMS `img=9` · `ann=51` | `tre_ghe_lai` | Người lái ở S1 kích thước người lớn (`249,6×383,6`) nhưng bị gán `age=child`, `can_review=true` ([ảnh](../../ket-qua/issue/oms_diep_img9_ann51.png)) |
| I-014 | OMS `img=12` · `ann=85` | `thieu_thuoc_tinh` | `#85` ở S2 để trống `belt` dù ảnh có đủ mặt nạ dây `#86` và `#87` ([ảnh](../../ket-qua/issue/oms_diep_img12_ann85.png)) |
| I-015 | OMS `img=23` · `ann=160` | `pose_dao_lr` | Pose `#160` ở S2 bị đánh ngược 7 cặp L/R hiển thị (`2..15`), vai R(6) x=219,1 < vai L(7) x=391,1 ([ảnh](../../ket-qua/issue/oms_diep_img23_ann160.png)) |

### 3. Kiểm tay 3 ảnh OMS ngoài cờ (cho Ô 4 `group_report.md`)

Tôi chọn 3 ảnh không bị cờ nào trên report và khác 3 ảnh Bảo đã xem (`img=6, 7, 22`):
- `img=24`: Hành khách `#166` ở S2 khoanh tay nên cổ tay bắt chéo (`x(11)=326,9 > x(10)=284,6`), trong khi hai vai vẫn đúng chiều (`217,5 < 390,1`) và mặt nạ dây `#167` dừng phía trên tay, không đè cổ tay. Không thấy lỗi lọt.
- `img=25`: Có 4 người gồm S1 thắt dây, S4 không thắt dây, và hai ghế S3, S5 đều là cặp `child_seat` đi kèm `person child` bật `can_review=true`, `belt=unknown`. Nhãn khớp với ảnh, không thấy lỗi lọt.
- `img=29`: Người ngồi S5 (`#198`) bị che hết thân dưới; kiểm tra bảng `pose_points.csv` thấy đúng 5 điểm mốc đầu (`1–5`) Visible, 9 điểm thân (`6–12, 14–15`) để `occluded=1`, 3 điểm (`13, 16, 17`) để `outside=1`, thuộc tính `belt=unknown` và đã gắn `scope=UNCERTAIN_SCOPE`. Không thấy lỗi lọt.

## Điều rút ra

Khi viết phần điểm cộng Vị trí Bài 3, ca đáng chú ý nhất là đoạn `cab_1006` từ frame 122 đến 188 (`camera=taplo`, `head=up`). Mở ảnh frame 150 thấy 50 điểm vẫn bám đúng mắt, mũi, miệng, nhưng do camera táp-lô đặt thấp nhìn hất lên khi tài xế ngửa mặt nên `y_tb(mắt)=391,9` lại lớn hơn `y_tb(mũi)=379,9`. Nếu chỉ kiểm cứng `y_mắt < y_mũi` thì sẽ cờ nhầm cả đoạn hợp lệ này. Vì vậy tôi cho phép ngoại lệ `camera == "taplo" and head == "up"` ở riêng cặp mắt–mũi, còn cặp mũi–miệng và mọi góc camera khác vẫn kiểm bình thường.

Tương tự ở `cab_1007` (clip đeo khẩu trang): 20 điểm môi mang `outside=1`, `x=""` nhưng vẫn giữ đủ dòng trong CSV nên không bị nhầm sang `thieu_skeleton`; riêng frame 90 có điểm 11 văng ra ngoài hộp 78,3 px cũng chỉ lên cờ `diem_ngoai_hop` mà không kéo theo cờ nhầm `nhay_diem` nhờ điều kiện trung vị độ lệch điểm.

Cách thiết kế này vẫn có hai giới hạn cần lưu ý khi kiểm lô thật:
- `thu_tu_doc` đang tin vào cột `head="up"` trên camera `taplo`; nếu nhãn `head` bị gán nhầm thành `up` ở một đoạn mắt–mũi bị đảo thật thì script sẽ bỏ lọt, nên vẫn cần mở ngẫu nhiên vài frame `head=up` để soát.
- `nhay_diem` chỉ bắt tốt các cú nhảy đột ngột kéo dài 1–5 frame rồi quay về nền; nếu điểm bị trượt chậm qua nhiều frame liên tiếp (mỗi bước dưới 10% bề rộng mặt) thì script không bắt được mà phải phát hiện qua video hoặc biểu đồ EAR/MAR.
