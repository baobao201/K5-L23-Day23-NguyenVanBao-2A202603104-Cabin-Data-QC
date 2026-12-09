"""qc_oms.py — Module QC OMS Bài 2 (Mặt nạ dây), Bài 4 (Pose 17) & OMS Nâng cao.

Phụ trách: Nguyễn Văn Bảo (@baobao201 · 2A202603104).
Lưu ý: Chỉ sửa file này (sau khi xong khung main) ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

from collections import defaultdict

import numpy as np
from PIL import Image, ImageDraw

from cabin_chuan import MOC_DAU, NGUONG_POSE_VISIBLE


def ve_mask_seatbelt(ann, width=1280, height=800):
    """Vẽ các polygon segmentation của annotation seatbelt ra mảng boolean (height, width)."""
    im = Image.new("L", (width, height), 0)
    dr = ImageDraw.Draw(im)
    for poly in ann.get("segmentation", []):
        if len(poly) >= 6:
            pts = [(poly[i], poly[i + 1]) for i in range(0, len(poly), 2)]
            dr.polygon(pts, fill=1)
    return np.asarray(im, dtype=bool)


def todo6_bai2_mat_na(L, flag):
    """TODO-6 (Bài 2 · mặt nạ dây an toàn, category 'seatbelt').

    - phan = "oms", doi_tuong = img_id, vi_tri = "ann=<id>[;<id>]", muc = "cao", bai = "Bài 2".
    - thieu_mat_na: person có belt == "fastened" nhưng ghế đó không có mặt nạ part == "diagonal".
      Lưu ý: nếu cả hai vai pose 6 và 7 đều KHÔNG Visible thì bỏ qua ở đây (nhường cho belt_khong_can_cu).
    - mat_na_phu_tay: cổ tay (pose 10, 11) Visible (x != "", occluded == "0", outside == "0")
      nằm bên trong pixel mặt nạ dây chéo (diagonal).
    - mat_na_trung: hai mặt nạ seatbelt cùng ảnh giao nhau > 30% diện tích mặt nạ nhỏ hơn.
    """
    pass


def todo7_bai4_pose(L, flag):
    """TODO-7 (Bài 4 · pose 17 điểm, L = trái ảnh = số lẻ).

    - phan = "oms", doi_tuong = img_id, vi_tri = f"ann={p['id']}", bai = "Bài 4".
    - thieu_pose (muc="cao"): person không có skeleton pose nào trong L["pose"].
    - pose_occ_out (muc="cao"): có điểm vừa occluded == "1" vừa outside == "1".
    - pose_thieu_scope (muc="tb"): số điểm Visible < NGUONG_POSE_VISIBLE (6), còn mốc đầu (MOC_DAU 1..5),
      nhưng scope != "UNCERTAIN_SCOPE".
    - pose_dao_lr (muc="cao"): kiểm vai x(7) < x(6) và hông x(13) < x(12).
      KHÔNG kiểm cổ tay 10/11 vì khoanh tay là hợp lệ!
    """
    pass


def tuychon_oms_nang_cao(L, flag):
    """(+) Điểm cộng OMS nâng cao.

    - seat_theo_hong (muc="tb"): trung điểm hông pose 12-13 rơi vào vùng ghế trong L["vung_ghe"] khác với attr seat.
    - belt_khong_can_cu (muc="tb"): belt == "fastened" nhưng cả hai vai 6, 7 không Visible và không thấy mặt nạ dây.
    - ghe_tre_lech (muc="tb"): person nằm trong bbox child_seat nhưng khác thuộc tính seat.
    - ghe_tre_khong_tre (muc="thap"): child_seat không có person age == "child" cùng ghế (mở ảnh xác nhận).
    """
    pass
