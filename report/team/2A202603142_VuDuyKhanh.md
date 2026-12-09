# Báo cáo cá nhân · Day 23

Vũ Duy Khanh · MSSV 2A202603142 · Nhóm Sói cô độc (L2)

## Phần việc và bằng chứng

Tôi viết bộ kiểm tra DMS để đối chiếu sự kiện với nhãn từng frame, tính EAR riêng cho từng mắt, kiểm tra MAR và so số sự kiện với kịch bản. Trên CAB-L01, grader nhận đủ 5/5 ca bắt buộc thuộc phần sự kiện và EAR, so với 2/5 ở bản ban đầu. Clip đeo kính `cab_9002` có 44 frame nhắm mắt thiếu sự kiện (80–123) và không có cờ EAR nhầm. [Mã nguồn](../../src/qc_dms.py) · [Bằng chứng lô luyện](../../ket-qua/checkpoint-khanh/CAB-L01/)

Trên CAB-B01, tôi quét 8 clip và đối chiếu 8 trong số 16 cờ DMS. Năm lỗi đầu xác định được từ bảng sự kiện và nhãn frame. Ví dụ, ở `cab_1002`, dòng 4 của `events.csv` có start 269 và end 120, trong khi toàn bộ 150 frame từ 120 đến 269 đều ghi `gaze=phone`. Tôi đề xuất sửa hai mốc của sự kiện này. [Report DMS](../../ket-qua/checkpoint-khanh/CAB-B01/report_dms.csv) · [Bảng 8 issue và hành động](../../ket-qua/_nhap_issue_khanh.csv)

Với ba cờ EAR/MAR, tôi đối chiếu đường viền mắt hoặc miệng trích từ video mô phỏng, điểm Bài 3, nhãn và biểu đồ. Tôi so cả các frame trước và sau đoạn bị cờ.

| Issue | Quan sát | Quyết định |
| --- | --- | --- |
| K-06 · `cab_1003` · 154–171 | Mắt trái trên ảnh vẫn mở, nhưng các điểm mí co lại gần một đường ngang. Mắt phải vẫn có độ mở bình thường. [Frame 162](../../ket-qua/issue/dms_khanh_cab_1003_f162.png) · [Biểu đồ](../../ket-qua/checkpoint-khanh/CAB-B01/xem_cab_1003_ear.png) | Giữ nhãn `eye=open`, sửa các điểm mí trái trong nhóm 14–21. |
| K-07 · `cab_1004` · 92–109 | Cả hai mắt đều khép như ở frame 80. Cả 18 frame đang ghi `open`, dù sự kiện `eyes_closed` phủ đến frame 109. [Frame 100](../../ket-qua/issue/dms_khanh_cab_1004_f100.png) · [Biểu đồ](../../ket-qua/checkpoint-khanh/CAB-B01/xem_cab_1004_ear.png) | Sửa nhãn thành `eye=closed`. Giữ sự kiện hiện có. |
| K-08 · `cab_1008` · 124–175 | Miệng mở rộng kéo dài rồi khép lại. MAR trung vị 0,955, gần đoạn ngáp đối chứng ở `cab_1004` (0,974). Ở đoạn nói của `cab_1005`, trung vị là 0,162. Trong 52 frame bị cờ có 32 nhãn `talk` và 20 nhãn `closed`. [Frame 149](../../ket-qua/issue/dms_khanh_cab_1008_f149.png) · [Biểu đồ](../../ket-qua/checkpoint-khanh/CAB-B01/xem_cab_1008_ear.png) | Sửa nhãn miệng và bổ sung sự kiện ngáp. Khi gán lại, lấy mốc bắt đầu và kết thúc theo video. |

## Hai mẫu ngoài cờ cho Ô 4

- **`cab_1005` · frame 30, 210, 320.** Cả ba frame nằm ngoài cờ 141–146. Ở frame 30, mắt khép trong một lần chớp ngắn, miệng hé khi nói. Ở 210 và 320, mắt mở, miệng khép. Các nhãn mắt và miệng khớp tại cả ba vị trí. [Frame 30](../../ket-qua/issue/dms_khanh_cab_1005_f30.png) · [Frame 210](../../ket-qua/issue/dms_khanh_cab_1005_f210.png) · [Frame 320](../../ket-qua/issue/dms_khanh_cab_1005_f320.png)
- **`cab_1006` · frame 40, 180, 310.** Clip có 0 cờ DMS trong lần chạy này. Ở ba frame được chọn, nhãn mắt mở và miệng khép khớp hình ảnh. Khi tra bảng điểm tại frame 40, tôi thấy thiếu cả nhóm lông mày phải. Kiểm tra tiếp toàn clip cho thấy cả 5 ID từ 5 đến 9 đều vắng ở **20–80, tổng cộng 61 frame**. Tôi ghi riêng phát hiện Bài 3 này để Điệp kiểm chéo và Bảo tránh đếm trùng khi gộp issue. [Frame 40](../../ket-qua/issue/dms_khanh_cab_1006_f40.png) · [Frame 180](../../ket-qua/issue/dms_khanh_cab_1006_f180.png) · [Frame 310](../../ket-qua/issue/dms_khanh_cab_1006_f310.png)

## Điều rút ra

Cùng một cờ EAR thấp dẫn đến hai cách sửa khác nhau. Ở K-06, đường viền mắt vẫn mở nên tôi sửa điểm. Ở K-07, cả video lẫn điểm đều cho thấy mắt nhắm nên tôi sửa nhãn. Sáu frame ngoài cờ chỉ đại diện cho những vị trí đã xem. Bảo có thể dùng các mã tạm và kết quả lấy mẫu này khi đối chiếu với report chính thức của nhóm.
