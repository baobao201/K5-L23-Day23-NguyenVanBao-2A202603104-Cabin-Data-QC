"""qc_dms.py — Module QC DMS Sự kiện, EAR, MAR & Kịch bản.

Phụ trách: Vũ Duy Khanh (@o0DzeroK0o · 2A202603142).
Lưu ý: Chỉ sửa file này ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

import statistics
from collections import Counter

from cabin_chuan import GIA_TRI, SO_FRAME_TOI_THIEU, SU_KIEN, ear_mat, mar, runs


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


def todo3_dms_su_kien_vs_frame(L, flag):
    """TODO-3 (DMS · đối chiếu 2 chiều giữa events.csv và frames.csv).

    - phan = "dms", doi_tuong = clip, vi_tri = f"{s}-{t}".
    - QUAN TRỌNG: Bỏ qua sự kiện có end < start hoặc độ dài < SO_FRAME_TOI_THIEU[ten]
      (đã do dms_bang_su_kien bắt; không bỏ qua sẽ cờ nhầm ca chớp mắt ngắn).
    - su_kien_vs_frame: eyes_closed chứa bất kỳ frame eye == "open";
      hoặc yawn/phone có < 50% số frame tương ứng (mouth == "yawn" / gaze == "phone").
    - frame_thieu_su_kien: đoạn liên tục (runs) eye=closed >= 16, mouth=yawn >= 30, gaze=phone >= 30
      nhưng không được sự kiện cùng loại phủ ít nhất 50% số frame.
    - gia_tri_khong_hop_le: tên event ngoài SU_KIEN, hoặc frame có eye/mouth/head/gaze ngoài GIA_TRI
      (gộp frame liền nhau bằng gop_frame).
    - chong_lan: hai sự kiện hợp lệ cùng clip, cùng loại event bị giao khoảng [s, t].
    """
    pass


def todo4_dms_ear(L, flag):
    """TODO-4 (DMS x Bài 3 · EAR theo từng clip, không dùng ngưỡng cứng 0.2).

    - Tính ear_mat(diem_dung_duoc(L, clip, frame), mat) riêng cho "mattrai" và "matphai".
    - Ngưỡng mắt mở của mỗi mắt = 0.45 * median(EAR các frame eye == "open" của chính clip đó).
    - Cờ đoạn >= 5 frame liên tiếp có eye == "open" nhưng EAR < ngưỡng.
    - Mẹo Precision: Nếu mattrai và matphai cùng báo trên đoạn giao nhau, gộp thành 1 cờ "ear_vs_nhan".
    """
    pass


def tuychon_dms_mar_kich_ban(L, flag):
    """(+) Điểm cộng MAR & đối chiếu kịch bản.

    - mar_vs_nhan: MAR cao (vượt ngưỡng so với nền mouth == "closed") >= 10 frame liên tiếp
      nhưng mouth != "yawn" -> flag("dms", clip, f"{s}-{t}", "mar_vs_nhan", "tb", "DMS x Bài 3", ...).
    - lech_kich_ban: đối chiếu số sự kiện hợp lệ của clip với L["kich_ban"][scenario]["su_kien_ky_vong"].
      Cờ cấp clip bắt buộc để vi_tri = "" (chuỗi rỗng).
    """
    pass
