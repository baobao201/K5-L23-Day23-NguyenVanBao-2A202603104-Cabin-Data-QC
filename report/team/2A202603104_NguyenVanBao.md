# Báo cáo cá nhân · Day 23

- MSSV: 2A202603104
- Họ và tên: Nguyễn Văn Bảo
- Tên nhóm: Sói cô độc (L2 · Lead · `@baobao201`)

## Phần việc và bằng chứng

1. **Setup và điều phối nhóm (Team Lead)**:
   - Thiết lập cấu trúc 4 module độc lập (`src/qc_hoso.py`, `src/qc_dms.py`, `src/qc_bai3.py`, `src/qc_oms.py`) nối vào [`src/kiem_cabin.py`](../../src/kiem_cabin.py), cập nhật [`TEAM.md`](../../TEAM.md) và biên soạn bộ hướng dẫn trong `guidelines/` để cả 4 thành viên làm song song không xung đột Git.
2. **Hoàn thiện module OMS [`src/qc_oms.py`](../../src/qc_oms.py)**:
   - **TODO-6 (Bài 2 · Mặt nạ dây an toàn)**: Cài đặt kiểm tra `thieu_mat_na` (có xét điều kiện ít nhất một vai Visible để tách khỏi lỗi đoán dây khi che ngực), `mat_na_phu_tay` (vẽ polygon ra mảng nhị phân bằng `PIL.ImageDraw.polygon` + `numpy`, kiểm tra cổ tay 10/11 Visible), và `mat_na_trung` (giao > 30% diện tích mặt nạ nhỏ hơn).
   - **TODO-7 (Bài 4 · Pose 17 điểm)**: Cài đặt kiểm tra `thieu_pose`, `pose_occ_out`, `pose_thieu_scope` (dưới 6 điểm Visible, còn mốc đầu 1–5 mà thiếu `UNCERTAIN_SCOPE`), và `pose_dao_lr` (chỉ kiểm vai `x(7) < x(6)` và hông `x(13) < x(12)`, không kiểm cổ tay để tránh cờ nhầm ca khoanh tay).
   - **Quy tắc nâng cao OMS (+2.5 điểm)**: Cài đặt `seat_theo_hong` (đối chiếu trung điểm hông 12–13 với `so_do_ghe.json`), `belt_khong_can_cu`, `ghe_tre_lech`, và `ghe_tre_khong_tre` (mức `thap`).
   - Kết quả kiểm thử phần OMS trên lô luyện `luyen/CAB-L01`: đạt **Recall bắt buộc 100% (7/7), Precision bắt buộc 100%, Recall nâng cao 100% (3/3)**, không cờ nhầm các ca hợp lệ (`be_tre_hop_le`, `ghe_tre_co_tre_hop_le`, `co_tay_bat_cheo_hop_le`, `che_nhung_thay_day_hop_le`).
3. **Xác nhận cờ và kiểm tay ngoài cờ trên `lo/CAB-B01`**:
   - Mở ảnh bằng `src/xem.py oms` và lưu 11 ảnh cắt vào `ket-qua/issue/oms_bao_*.png`, ghi nhận 11 dòng vào danh sách issue nhóm [`ket-qua/issue_list.csv`](../../ket-qua/issue_list.csv) (`I-001` → `I-011`):
     - 5 cờ OMS mức `cao` (toàn bộ nhóm Bài 2: `img=17 ann=117`, `img=19 ann=131;132`, `img=21 ann=146;145`; nhóm Bài 4: `img=26 ann=180`, `img=31 ann=206`). *(4 cờ OMS mức `cao` còn lại: `img=3`, `img=9`, `img=12`, `img=23` do Nguyễn Tuấn Điệp đối chiếu tại `I-012` → `I-015`).*
     - 1 cờ `pose_thieu_scope` mức `tb` (`img=28 ann=194`) và 5 cờ OMS nâng cao (`img=15 ann=106;107`, `img=33 ann=219`, `img=38 ann=246`, `img=36 ann=237`, `img=37 ann=242`).
   - **Tích hợp & tổng hợp Ô 4 (Giai đoạn 2 & 4)**: Merge nhánh của cả 4 thành viên vào `main`, tái tạo báo cáo chính thức [`ket-qua/report_CAB-B01.csv`](../../ket-qua/report_CAB-B01.csv) (69 cờ), gộp 43 dòng issue đã xác nhận vào [`ket-qua/issue_list.csv`](../../ket-qua/issue_list.csv) và hoàn thiện Ô 4 tại [`report/team/group_report.md`](group_report.md).
   - **Kiểm tay ngoài cờ (3 ảnh OMS không bị cờ)**: Mở kiểm tra trực tiếp `img=6` (`item` bỏ quên ở S4), `img=7` (người lớn bế trẻ hợp lệ ở S3), và `img=22` (mặt nạ dây chéo ở S2 đã được khoét đúng 2 polygon quanh cổ tay đặt lên dây). Kết quả: **0 lỗi lọt** trên 3 ảnh mẫu ngoài cờ, xác nhận script xử lý đúng các ngoại lệ hợp lệ.

## Điều rút ra

Cờ gây chú ý nhất cần kiểm tay là quy tắc `ghe_tre_khong_tre` mức `thap`: trên `lo/CAB-B01`, cùng một cấu trúc nhãn (`child_seat` không có `person age=child` đi kèm) nhưng khi mở ảnh bằng `xem.py oms` lại cho hai kết luận trái ngược nhau — ở `img=36` (`ann=237`, ghế S3) ảnh cho thấy rõ có em bé ngồi trong ghế nhưng annotator đã bỏ sót hoàn toàn box `person` (`loi_that`, cần bổ sung box trẻ), còn ở `img=37` (`ann=242`, ghế S4) ghế trẻ em hoàn toàn trống (`hop_le`, giữ nguyên). Tương tự với Bài 2, so sánh `img=21` (`ann=146;145`, polygon tô đè xuyên qua cổ tay `10`) với ảnh ngoài cờ `img=22` (tách thành 2 polygon chừa phần tay) cho thấy script kiểm hình học chỉ phát hiện được các mâu thuẫn giữa các nhãn đã vẽ, không tự nhìn thấy đối tượng bị thiếu hoàn toàn nếu thiếu bước mở ảnh đối chứng.
