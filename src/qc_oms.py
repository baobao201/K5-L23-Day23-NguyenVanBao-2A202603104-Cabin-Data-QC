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


def _is_visible(pt):
    """Kiểm tra một điểm pose có tọa độ rõ và không bị che / ngoài ảnh."""
    return pt is not None and pt["x"] != "" and pt["occluded"] == "0" and pt["outside"] == "0"


def _has_xy(pt):
    """Kiểm tra một điểm pose có tọa độ và không nằm ngoài ảnh."""
    return pt is not None and pt["x"] != "" and pt["outside"] == "0"


def _kich_thuoc_anh(L):
    """Trả dict image_id -> (width, height) từ metadata COCO."""
    return {int(im["id"]): (int(im["width"]), int(im["height"])) for im in L["coco"]["images"]}


def _center_in_bbox(inner_bbox, outer_bbox):
    """Kiểm tra tâm của inner_bbox có nằm trong outer_bbox không."""
    ix, iy, iw, ih = inner_bbox
    ox, oy, ow, oh = outer_bbox
    cx, cy = ix + iw / 2, iy + ih / 2
    return ox <= cx <= ox + ow and oy <= cy <= oy + oh


def todo6_bai2_mat_na(L, flag):
    """TODO-6 (Bài 2 · mặt nạ dây an toàn, category 'seatbelt')."""
    ten = L["ten_lop"]
    for img_id, (w, h) in sorted(_kich_thuoc_anh(L).items()):
        anns = L["anh"].get(img_id, [])
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        belts = [a for a in anns if ten[a["category_id"]] == "seatbelt"]
        masks = {b["id"]: ve_mask_seatbelt(b, w, h) for b in belts}

        for p in persons:
            at = p.get("attributes", {})
            if at.get("belt") != "fastened":
                continue
            seat = at.get("seat")
            pts = L["pose"].get(p["id"], {})
            sh_vis = _is_visible(pts.get(6)) or _is_visible(pts.get(7))
            has_diag = any(
                b.get("attributes", {}).get("part") == "diagonal"
                and (
                    (seat and b.get("attributes", {}).get("seat") == seat)
                    or _center_in_bbox(b["bbox"], p["bbox"])
                )
                for b in belts
            )
            if not has_diag and sh_vis:
                flag("oms", img_id, f"ann={p['id']}", "thieu_mat_na", "cao", "Bài 2",
                     f"ghế {seat}: belt=fastened nhưng thiếu mặt nạ dây chéo")

        for b in belts:
            if b.get("attributes", {}).get("part") != "diagonal":
                continue
            m = masks[b["id"]]
            for p in persons:
                pts = L["pose"].get(p["id"], {})
                for wp in (10, 11):
                    pt = pts.get(wp)
                    if _is_visible(pt):
                        ix = min(max(int(round(float(pt["x"]))), 0), w - 1)
                        iy = min(max(int(round(float(pt["y"]))), 0), h - 1)
                        if m[iy, ix]:
                            flag("oms", img_id, f"ann={b['id']};{p['id']}", "mat_na_phu_tay", "cao", "Bài 2",
                                 f"mặt nạ #{b['id']} phủ cổ tay điểm {wp} của #{p['id']}")
                            break

        for i in range(len(belts)):
            for j in range(i + 1, len(belts)):
                b1, b2 = belts[i], belts[j]
                m1, m2 = masks[b1["id"]], masks[b2["id"]]
                nho = min(int(m1.sum()), int(m2.sum()))
                if nho > 0:
                    giao = int(np.logical_and(m1, m2).sum())
                    if giao / nho > 0.30:
                        flag("oms", img_id, f"ann={b1['id']};{b2['id']}", "mat_na_trung", "cao", "Bài 2",
                             f"hai mặt nạ trùng {giao / nho:.1%} diện tích")


def todo7_bai4_pose(L, flag):
    """TODO-7 (Bài 4 · pose 17 điểm, L = trái ảnh = số lẻ)."""
    ten = L["ten_lop"]
    for img_id in sorted(_kich_thuoc_anh(L)):
        for p in L["anh"].get(img_id, []):
            if ten[p["category_id"]] != "person":
                continue
            pts = L["pose"].get(p["id"], {})
            if not pts or not any(_has_xy(r) for r in pts.values()):
                flag("oms", img_id, f"ann={p['id']}", "thieu_pose", "cao", "Bài 4",
                     "person không có skeleton pose")
                continue

            bad_pts = [k for k, r in sorted(pts.items()) if r["occluded"] == "1" and r["outside"] == "1"]
            if bad_pts:
                flag("oms", img_id, f"ann={p['id']}", "pose_occ_out", "cao", "Bài 4",
                     f"điểm {bad_pts} vừa occluded=1 vừa outside=1")

            vis_cnt = sum(1 for r in pts.values() if _is_visible(r))
            con_dau = any(_has_xy(pts.get(k)) for k in MOC_DAU)
            scope = next((r["scope"] for r in pts.values() if r["scope"]), "")
            if vis_cnt < NGUONG_POSE_VISIBLE and con_dau and scope != "UNCERTAIN_SCOPE":
                flag("oms", img_id, f"ann={p['id']}", "pose_thieu_scope", "tb", "Bài 4",
                     f"chỉ {vis_cnt}/17 điểm Visible nhưng thiếu UNCERTAIN_SCOPE")

            dao = []
            for r_id, l_id, ten_cap in ((6, 7, "vai"), (12, 13, "hông")):
                if _has_xy(pts.get(r_id)) and _has_xy(pts.get(l_id)):
                    if float(pts[l_id]["x"]) >= float(pts[r_id]["x"]):
                        dao.append(ten_cap)
            if dao:
                flag("oms", img_id, f"ann={p['id']}", "pose_dao_lr", "cao", "Bài 4",
                     f"đảo L/R ở {','.join(dao)} (L số lẻ phải bên trái ảnh)")


def tuychon_oms_nang_cao(L, flag):
    """(+) Điểm cộng OMS nâng cao."""
    ten = L["ten_lop"]
    for img_id in sorted(_kich_thuoc_anh(L)):
        anns = L["anh"].get(img_id, [])
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        belts = [a for a in anns if ten[a["category_id"]] == "seatbelt"]
        cseats = [a for a in anns if ten[a["category_id"]] == "child_seat"]

        ghe = defaultdict(list)
        for p in persons:
            s = p.get("attributes", {}).get("seat")
            if s:
                ghe[s].append(p)
        trung_ghe_ids = set()
        for ps in ghe.values():
            tuoi = {x.get("attributes", {}).get("age") or "chua_gan" for x in ps}
            if len(ps) > 1 and not (len(ps) == 2 and {"adult", "child"} == tuoi):
                trung_ghe_ids.update(x["id"] for x in ps)

        ghe_tre_lech_ids = set()
        for cs in cseats:
            cs_seat = cs.get("attributes", {}).get("seat")
            co_tre = False
            for p in persons:
                pat = p.get("attributes", {})
                in_box = _center_in_bbox(p["bbox"], cs["bbox"])
                if in_box and pat.get("seat") and cs_seat and pat.get("seat") != cs_seat:
                    ghe_tre_lech_ids.add(p["id"])
                    flag("oms", img_id, f"ann={cs['id']};{p['id']}", "ghe_tre_lech", "tb", "Bài 1",
                         f"person seat={pat.get('seat')} nằm trong child_seat seat={cs_seat}")
                if pat.get("age") == "child" and (pat.get("seat") == cs_seat or in_box):
                    co_tre = True
            if not co_tre:
                flag("oms", img_id, f"ann={cs['id']}", "ghe_tre_khong_tre", "thap", "Bài 1",
                     f"child_seat ghế {cs_seat} chưa có nhãn person child (mở ảnh xem ghế trống hay sót nhãn)")

        for p in persons:
            at = p.get("attributes", {})
            seat = at.get("seat")
            pts = L["pose"].get(p["id"], {})
            if _has_xy(pts.get(12)) and _has_xy(pts.get(13)) and p["id"] not in trung_ghe_ids and p["id"] not in ghe_tre_lech_ids:
                mx = (float(pts[12]["x"]) + float(pts[13]["x"])) / 2
                my = (float(pts[12]["y"]) + float(pts[13]["y"])) / 2
                for g, (x1, y1, x2, y2) in L["vung_ghe"].items():
                    if x1 <= mx <= x2 and y1 <= my <= y2:
                        if seat and seat != g:
                            flag("oms", img_id, f"ann={p['id']}", "seat_theo_hong", "tb", "Bài 1 × Bài 4",
                                 f"gán seat={seat} nhưng trung điểm hông ở {g}")
                        break

            if at.get("belt") == "fastened":
                sh_vis = _is_visible(pts.get(6)) or _is_visible(pts.get(7))
                has_belt = any(
                    (seat and b.get("attributes", {}).get("seat") == seat)
                    or _center_in_bbox(b["bbox"], p["bbox"])
                    for b in belts
                )
                if not sh_vis and not has_belt:
                    flag("oms", img_id, f"ann={p['id']}", "belt_khong_can_cu", "tb", "Bài 1",
                         f"ghế {seat}: belt=fastened nhưng hai vai bị che và không thấy dây")
