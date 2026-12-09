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
        for p in L["diem"].get((clip, frame), [])
        if p["x"] != "" and p["y"] != "" and p["outside"] == "0"
    }


def _mean(vals):
    return sum(vals) / len(vals)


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
    for clip, frs in L["frames"].items():
        trung = {}
        thieu = {}
        occ_out = {}
        dao = {}

        for fr in frs:
            f = int(fr["frame"])
            rows = L["diem"].get((clip, f), [])
            if not rows:
                thieu[f] = sorted(SKELETON)
                continue

            by_group = defaultdict(list)
            bad_occ = []
            for r in rows:
                by_group[r["group"]].append(r)
                if r["occluded"] == "1" and r["outside"] == "1":
                    bad_occ.append(int(r["point_id"]))
            if bad_occ:
                occ_out[f] = sorted(set(bad_occ))

            dup_info = []
            missing_sk = set()
            flipped = set()
            for grp, grows in by_group.items():
                counts = Counter(int(r["point_id"]) for r in grows)
                dups = sorted(pid for pid, cnt in counts.items() if cnt > 1)
                if dups:
                    dup_info.append(f"{grp}:{dups}")

                present_ids = set(counts)
                for ten_sk, ds_id in SKELETON.items():
                    if not (set(ds_id) & present_ids):
                        missing_sk.add(ten_sk)

                xs = {
                    int(r["point_id"]): float(r["x"])
                    for r in grows
                    if r["x"] != "" and r["y"] != "" and r["outside"] == "0"
                }
                mt = [xs[p] for p in SKELETON["mattrai"] if p in xs]
                mp = [xs[p] for p in SKELETON["matphai"] if p in xs]
                if mt and mp and _mean(mt) >= _mean(mp):
                    flipped.add("mattrai/matphai")

                lmt = [xs[p] for p in SKELETON["longmaytrai"] if p in xs]
                lmp = [xs[p] for p in SKELETON["longmayphai"] if p in xs]
                if lmt and lmp and _mean(lmt) >= _mean(lmp):
                    flipped.add("longmaytrai/longmayphai")

            if dup_info:
                trung[f] = ", ".join(dup_info)
            if missing_sk:
                thieu[f] = sorted(missing_sk)
            if flipped:
                dao[f] = sorted(flipped)

        for a, b in gop_frame(trung):
            flag("dms", clip, f"{a}-{b}", "trung_point_id", "cao", "Bài 3",
                 f"lặp point_id trong cùng group (vd frame {a}: {trung[a]})")

        for a, b in gop_frame(thieu):
            sk_all = sorted({sk for f in range(a, b + 1) for sk in thieu.get(f, [])})
            flag("dms", clip, f"{a}-{b}", "thieu_skeleton", "cao", "Bài 3",
                 f"thiếu hẳn skeleton: {', '.join(sk_all)}")

        for a, b in gop_frame(occ_out):
            pids = sorted({p for f in range(a, b + 1) for p in occ_out.get(f, [])})
            flag("dms", clip, f"{a}-{b}", "occ_va_out", "cao", "Bài 3",
                 f"điểm vừa occluded=1 vừa outside=1: point_id {pids}")

        for a, b in gop_frame(dao):
            parts = sorted({p for f in range(a, b + 1) for p in dao.get(f, [])})
            flag("dms", clip, f"{a}-{b}", "dao_trai_phai", "cao", "Bài 3",
                 f"đảo trái/phải theo ảnh ({', '.join(parts)})")


def tuychon_bai3_vi_tri(L, flag):
    """(+) Điểm cộng Vị trí Bài 3. Gộp frame liền nhau bằng gop_frame().

    - diem_ngoai_hop (muc="tb"): điểm outside == "0" nằm ngoài hộp mặt [face_x1, face_y1, face_x2, face_y2] (có dung sai nhỏ).
    - nhay_diem (muc="tb"): tâm skeleton nhảy > 10% bề rộng hộp mặt giữa 2 frame liên tiếp (bắt đúng frame đơn lẻ bị lệch).
    - thu_tu_doc (muc="thap"): vi phạm y_tb(mắt 14-29) < y_tb(mũi 10-13) < y_tb(miệng 30-49) (mức thấp để người mở video xem).
    """
    pad = 2.0
    cam_theo_clip = {}
    for r in L.get("manifest", []):
        ten_file = r.get("file", "")
        clip_id = ten_file[:-4] if ten_file.endswith(".mp4") else ten_file
        if clip_id:
            cam_theo_clip[clip_id] = r.get("camera", "")

    for clip, frs in L["frames"].items():
        cam = cam_theo_clip.get(clip, "")
        ngoai_hop = {}
        thu_tu = {}
        frames_info = []

        for fr in frs:
            f = int(fr["frame"])
            pts = diem_dung_duoc(L, clip, f)
            if not (fr.get("face_x1") and fr.get("face_y1") and fr.get("face_x2") and fr.get("face_y2")):
                frames_info.append((f, None, {}))
                continue

            x1, y1 = float(fr["face_x1"]), float(fr["face_y1"])
            x2, y2 = float(fr["face_x2"]), float(fr["face_y2"])
            fw = x2 - x1
            cx, cy = (x1 + x2) / 2.0, (y1 + y2) / 2.0

            # 1) Điểm nằm ngoài hộp mặt (có dung sai pad)
            in_box = {}
            out_pts = []
            for pid, (px, py) in pts.items():
                margin = max(x1 - px, px - x2, y1 - py, py - y2, 0.0)
                if margin > pad:
                    out_pts.append((pid, margin))
                else:
                    in_box[pid] = (px - cx, py - cy)
            if out_pts:
                out_pts.sort(key=lambda item: (-item[1], item[0]))
                ngoai_hop[f] = out_pts
            frames_info.append((f, fw, in_box))

            # 3) Thứ tự dọc mắt < mũi < miệng theo tọa độ y ảnh (y tăng từ trên xuống)
            # Ngoại lệ hợp lệ đã nêu trong guideline: camera táp-lô khi ngửa mặt (head="up")
            # có thể làm mắt thấp hơn mũi trong ảnh, nhưng mũi vẫn phải trên miệng.
            ym = [pts[p][1] for p in range(14, 30) if p in pts]
            yn = [pts[p][1] for p in range(10, 14) if p in pts]
            yk = [pts[p][1] for p in range(30, 50) if p in pts]
            reasons = []
            if ym and yn and _mean(ym) >= _mean(yn):
                if not (cam == "taplo" and fr.get("head") == "up"):
                    reasons.append(f"y_mat({_mean(ym):.1f})>=y_mui({_mean(yn):.1f})")
            if yn and yk and _mean(yn) >= _mean(yk):
                reasons.append(f"y_mui({_mean(yn):.1f})>=y_mieng({_mean(yk):.1f})")
            if ym and yk and _mean(ym) >= _mean(yk):
                reasons.append(f"y_mat({_mean(ym):.1f})>=y_mieng({_mean(yk):.1f})")
            if reasons:
                thu_tu[f] = reasons

        # 2) Nhảy điểm: chỉ dùng các điểm trong hộp mặt để tránh trùng với diem_ngoai_hop,
        #    và đòi hỏi độ lệch so với CẢ frame trước, frame sau lẫn trung điểm 2 frame lân cận
        #    đều > 10% bề rộng mặt -> bắt đúng frame nhảy đơn lẻ, tránh cờ nhầm biên dao_trai_phai.
        nhay = {}
        for idx in range(1, len(frames_info) - 1):
            f_prev, fw_prev, pts_prev = frames_info[idx - 1]
            f_cur, fw_cur, pts_cur = frames_info[idx]
            f_next, fw_next, pts_next = frames_info[idx + 1]
            if not fw_cur or fw_cur <= 0 or f_cur - f_prev != 1 or f_next - f_cur != 1:
                continue

            hit = []
            for ten_sk, ds_id in SKELETON.items():
                common = [p for p in ds_id if p in pts_prev and p in pts_cur and p in pts_next]
                if len(common) < max(2, len(ds_id) // 2):
                    continue
                cp = (_mean([pts_prev[p][0] for p in common]), _mean([pts_prev[p][1] for p in common]))
                cc = (_mean([pts_cur[p][0] for p in common]), _mean([pts_cur[p][1] for p in common]))
                cn = (_mean([pts_next[p][0] for p in common]), _mean([pts_next[p][1] for p in common]))
                mid = ((cp[0] + cn[0]) / 2.0, (cp[1] + cn[1]) / 2.0)

                dp = math.hypot(cc[0] - cp[0], cc[1] - cp[1]) / fw_cur
                dn = math.hypot(cc[0] - cn[0], cc[1] - cn[1]) / fw_cur
                dm = math.hypot(cc[0] - mid[0], cc[1] - mid[1]) / fw_cur
                if dp > 0.10 and dn > 0.10 and dm > 0.10:
                    hit.append((ten_sk, dm))
            if hit:
                nhay[f_cur] = hit

        for a, b in gop_frame(ngoai_hop):
            sample = ngoai_hop[a][0]
            flag("dms", clip, f"{a}-{b}", "diem_ngoai_hop", "tb", "Bài 3",
                 f"điểm nằm ngoài hộp mặt >{pad:.0f}px (vd frame {a}: point_id {sample[0]} lệch {sample[1]:.1f}px)")

        for a, b in gop_frame(nhay):
            sks = sorted({sk for f in range(a, b + 1) for sk, _ in nhay.get(f, [])})
            max_ratio = max(r for f in range(a, b + 1) for _, r in nhay.get(f, []))
            flag("dms", clip, f"{a}-{b}", "nhay_diem", "tb", "Bài 3",
                 f"tâm skeleton nhảy >10% bề rộng mặt ({', '.join(sks)}, lệch {max_ratio:.1%})")

        for a, b in gop_frame(thu_tu):
            flag("dms", clip, f"{a}-{b}", "thu_tu_doc", "thap", "Bài 3",
                 f"vi phạm thứ tự dọc mắt<mũi<miệng (vd frame {a}: {'; '.join(thu_tu[a])})")
