"""qc_bai3.py — Module QC Bài 3 Facial Landmark 50.

Phụ trách: Nguyễn Tuấn Điệp (@diepnguyentuan · 2A202603057).
Lưu ý: Chỉ sửa file này ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

import math
from collections import Counter, defaultdict

from cabin_chuan import SKELETON


def gop_frame(frames, gap=1):
    """[3,4,5,9,10] -> [[3,5],[9,10]]: gộp các frame liền nhau để báo theo đoạn."""
    out = []
    for f in sorted(set(frames)):
        if out and f - out[-1][1] <= gap:
            out[-1][1] = f
        else:
            out.append([f, f])
    return out


def diem_dung_duoc(L, clip, frame):
    """dict point_id -> (x, y) cho các điểm có tọa độ và outside == '0'."""
    return {
        int(p["point_id"]): (float(p["x"]), float(p["y"]))
        for p in L["diem"][(clip, frame)]
        if p["x"] != "" and p["outside"] == "0"
    }


def todo5_bai3_cau_truc(L, flag):
    """TODO-5 (Bài 3 · cấu trúc 50 điểm mỗi frame). Gộp frame liền nhau bằng gop_frame().

    - phan = "dms", doi_tuong = clip, vi_tri = f"{a}-{b}", muc = "cao", bai = "Bài 3".
    - trung_point_id: lặp point_id trong cùng group ở một frame.
    - thieu_skeleton: mọi điểm của một skeleton trong SKELETON đều KHÔNG có dòng nào trong CSV
      (lưu ý: đeo khẩu trang làm điểm môi outside="1", x="" nhưng vẫn có dòng -> hợp lệ, KHÔNG cờ!).
    - occ_va_out: điểm vừa occluded == "1" vừa outside == "1".
    - dao_trai_phai: trái/phải TÍNH THEO ẢNH -> trung bình x(mattrai 14-21) >= x(matphai 22-29)
      hoặc trung bình x(longmaytrai 0-4) >= x(longmayphai 5-9).
    """
    pass


def tuychon_bai3_vi_tri(L, flag):
    """(+) Điểm cộng Vị trí Bài 3. Gộp frame liền nhau bằng gop_frame().

    - diem_ngoai_hop (muc="tb"): điểm outside == "0" nằm ngoài hộp mặt [face_x1, face_y1, face_x2, face_y2] (có dung sai nhỏ).
    - nhay_diem (muc="tb"): tâm skeleton nhảy > 10% bề rộng hộp mặt giữa 2 frame liên tiếp (bắt đúng frame đơn lẻ bị lệch).
    - thu_tu_doc (muc="thap"): vi phạm y_tb(mắt 14-29) < y_tb(mũi 10-13) < y_tb(miệng 30-49) (mức thấp để người mở video xem).
    """
    pass
