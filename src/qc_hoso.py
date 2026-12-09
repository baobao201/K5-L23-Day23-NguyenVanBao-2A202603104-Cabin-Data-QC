"""qc_hoso.py — Module QC Hồ sơ (Ô 1, Ô 2, Ô 3).

Phụ trách: Hồ Trung Kiên (@TrungKien0905 · 2A202603090).
Lưu ý: Chỉ sửa file này và ket-qua/prompt_ai.md ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

import re
from collections import Counter, defaultdict

# Đổi thành True ngay khi bạn cài đặt xong hoso_danh_tinh_chuan() để thay thế hoso_danh_tinh_co_ban() (tránh bẫy "GPS tắt")
DA_LAM_DANH_TINH = False

# Đổi thành True ngay khi bạn cài đặt xong todo1_hoso_phieu() để tự động tắt hoso_thieu_phieu_co_ban() trong main()
DA_LAM_TODO1 = False


def hoso_danh_tinh_chuan(L, flag):
    """Thay thế hoso_danh_tinh_co_ban để tránh bẫy 'GPS tắt' (gps_bay).

    - phan = "hoso", doi_tuong = r["file"], vi_tri = "file" hoặc "ghi_chu", muc = "cao", bai = "Ô 2".
    - quy_tac = "danh_tinh_ten": khớp tên thật dạng Ho_Ten ([A-Z][a-z]+_[A-Z][a-z]+).
    - quy_tac = "danh_tinh_gps": có chữ GPS/gps VÀ có cặp tọa độ số thực (vd: 10.7769,106.7009).
      Không cờ chuỗi chỉ có chữ 'GPS tắt' mà không có tọa độ!
    """
    pass


def todo1_hoso_phieu(L, flag):
    """TODO-1 (Ô 2 · kiểm phiếu đồng ý). Chỉ xét dòng manifest có r["source"] == "real" (bỏ qua "synth").

    - phan = "hoso", doi_tuong = r["file"], vi_tri = "consent_id", muc = "cao", bai = "Ô 2".
    - quy_tac = "thieu_phieu": clip real nhưng consent_id trống.
    - quy_tac = "phieu_khong_ton_tai": consent_id không có trong L["phieu"].
    - quy_tac = "phieu_sai_nguoi": L["phieu"][cid]["person_id"] != r["person_id"].
    - quy_tac = "phieu_khong_hop_le": thiếu bất kỳ 1 trong 6 ô tick == "1"
      (muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi), hoặc nguoi_tick != "nguoi_tham_gia",
      hoặc trang_thai != "hieu_luc" (ví dụ "da_rut").
    """
    pass


def todo2_hoso_chia_tap_ma_tran(L, flag):
    """TODO-2 (Ô 1, Ô 3 · chia tập & ma trận phủ).

    - synth_trong_test: r["source"] != "real" (tức "synth") mà L["chia_tap"].get(r["file"]) == "test"
      -> flag("hoso", r["file"], "split", "synth_trong_test", "cao", "Ô 3", ...).
    - ro_ri_nguoi: cùng một person_id xuất hiện ở cả "train" và "test" trong chia_tap.csv
      -> báo 1 lần mỗi người: flag("hoso", person_id, "split", "ro_ri_nguoi", "cao", "Ô 3", ...).
    - o_thieu: đếm clip THẬT (source == "real") theo (phu_kien từ L["nguoi"][person_id], light từ manifest).
      Với mỗi hàng/cột trong L["muc_tieu"], nếu đếm < L["muc_tieu"]["muc_tieu_moi_o"]
      -> flag("hoso", "ma_tran", f"{phu_kien}|{light}", "o_thieu", "tb", "Ô 1", ...).
    """
    pass


def tuychon_danh_tinh_nang_cao(L, flag):
    """(+) Điểm cộng Danh tính nâng cao (xét trên cột "file" và "ghi_chu" của manifest).

    - danh_tinh_ten_nang_cao: tên viết thường nối bằng '.' / '_' / '-' (vd: tran.thi.binh_...), tránh trùng Ho_Ten đã bắt.
    - danh_tinh_gps_nang_cao: cặp tọa độ số thực nhưng KHÔNG có chữ GPS/gps.
    - danh_tinh_bien_so: biển số xe kiểu Việt Nam (vd: 30A-512.34).
    """
    pass
