# Checkpoint DMS · Vũ Duy Khanh

Tôi chạy bộ kiểm tra ở commit `c63b58c` trên CAB-L01 và CAB-B01. Hai bảng `report_dms.csv` trích các dòng `phan=dms` từ kết quả của commit này.

## Lô luyện CAB-L01

Grader nhận đủ 5/5 ca bắt buộc thuộc phần sự kiện và EAR của tôi. Ở `cab_9002`, 44 frame từ 80 đến 123 có nhãn mắt nhắm nhưng thiếu sự kiện phủ. Clip đeo kính này có 0 cờ `ear_vs_nhan`. [Cờ DMS lô luyện](CAB-L01/report_dms.csv) · [Biểu đồ](CAB-L01/xem_cab_9002_ear.png) · [Frame 85](CAB-L01/xem_cab_9002_f85.png)

## Lô chấm CAB-B01

Tôi quét 8 clip và thu được 16 cờ DMS. Tôi đã đối chiếu 5 lỗi với `events.csv` và `frames.csv`. Chẳng hạn, sự kiện `phone` ở dòng 4 của `cab_1002` ghi start 269, end 120, trong khi cả 150 frame từ 120 đến 269 đều có nhãn `gaze=phone`. Bảng 5 lỗi ghi mã cờ, khoảng frame, đường dẫn ảnh và hành động đề xuất. [16 cờ DMS](CAB-B01/report_dms.csv) · [5 lỗi đã xác nhận](CAB-B01/issue_da_xac_nhan.csv)

Tôi đã xuất frame và biểu đồ cho cả ba cờ EAR/MAR. Ba đoạn sau chờ kiểm tay trên video trước khi quyết định sửa nhãn hay sửa điểm.

| Clip | Cờ | Khoảng frame | Bằng chứng |
| --- | --- | --- | --- |
| cab_1003 | EAR mắt trái thấp khi nhãn mắt mở | 154–171 | [Frame 162](CAB-B01/dms_khanh_cab_1003_f162.png) · [Biểu đồ](CAB-B01/xem_cab_1003_ear.png) |
| cab_1004 | EAR cả hai mắt thấp khi nhãn mắt mở | 92–109 | [Frame 100](CAB-B01/dms_khanh_cab_1004_f100.png) · [Biểu đồ](CAB-B01/xem_cab_1004_ear.png) |
| cab_1008 | MAR cao trong khi nhãn miệng khác `yawn` | 124–175 | [Frame 149](CAB-B01/dms_khanh_cab_1008_f149.png) · [Biểu đồ](CAB-B01/xem_cab_1008_ear.png) |

Tôi cũng đã xuất 6 frame ngoài cờ để kiểm tay. Ở `cab_1005`, các frame 30, 210, 320 nằm ngoài cờ 141–146. Ở `cab_1006`, các frame 40, 180, 310 lấy từ clip có 0 cờ DMS trong lần chạy này. Kết luận kiểm tay và mã issue cuối cùng chờ đối chiếu với report chính thức của nhóm. [Ảnh và biểu đồ CAB-B01](CAB-B01/)
