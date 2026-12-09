# Checkpoint DMS · Vũ Duy Khanh

Tôi chạy lại checker trên commit `769167d`, sau khi cập nhật `main` đến `0e8da57`. Kết quả DMS khớp từng dòng với bản `c63b58c`. [Mã kiểm tra](../../src/qc_dms.py) · [Báo cáo cá nhân](../../report/team/2A202603142_VuDuyKhanh.md)

| Lô | Kết quả | Bằng chứng |
| --- | --- | --- |
| CAB-L01 | Grader nhận đủ 5/5 ca bắt buộc về sự kiện và EAR. Clip đeo kính có 0 cờ EAR nhầm. | [10 cờ DMS](CAB-L01/report_dms.csv) · [Biểu đồ](CAB-L01/xem_cab_9002_ear.png) · [Frame 85](CAB-L01/xem_cab_9002_f85.png) |
| CAB-B01 | Checker sinh 16 cờ trên 8 clip. Tôi chọn và đối chiếu 8 cờ, gồm cả 2 cờ EAR và 1 cờ MAR. | [16 cờ DMS](CAB-B01/report_dms.csv) · [8 issue đã đối chiếu](../_nhap_issue_khanh.csv) · [Ảnh frame](../issue/) |

Các mã `K-01` đến `K-08` dành cho Bảo đối chiếu với report chính thức trước khi gộp. Báo cáo cá nhân ghi thêm kết quả hai mẫu ngoài cờ, trong đó có đoạn thiếu điểm lông mày phải để Điệp kiểm chéo.
