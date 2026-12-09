"""qc_bai3.py — Module QC Bài 3 Facial Landmark 50.

Phụ trách: Nguyễn Tuấn Điệp (@diepnguyentuan · 2A202603057).
Lưu ý: Chỉ sửa file này ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

import math
import statistics
from collections import Counter, defaultdict

from cabin_chuan import SKELETON

_LR_SKELETONS = {"mattrai", "matphai", "longmaytrai", "longmayphai"}
_MAT_TRAI_IDS = set(SKELETON["mattrai"])
_MAT_PHAI_IDS = set(SKELETON["matphai"])
_MAY_TRAI_IDS = set(SKELETON["longmaytrai"])
_MAY_PHAI_IDS = set(SKELETON["longmayphai"])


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
    out = {}
    for p in L["diem"].get((clip, frame), []):
        x_s = p["x"].strip()
        y_s = p["y"].strip()
        if x_s != "" and y_s != "" and p["outside"].strip() == "0":
            out[int(p["point_id"])] = (float(x_s), float(y_s))
    return out


def _mean(vals):
    return sum(vals) / len(vals)


def _kiem_tra_dao_lr_nhom(grows):
    """Trả tập bộ phận bị đảo trái/phải theo ảnh trong 1 group (không bị ghi đè khi trùng point_id)."""
    mt, mp, lmt, lmp = [], [], [], []
    for r in grows:
        x_s = r["x"].strip()
        y_s = r["y"].strip()
        if x_s == "" or y_s == "" or r["outside"].strip() != "0":
            continue
        pid = int(r["point_id"])
        xv = float(x_s)
        if pid in _MAT_TRAI_IDS:
            mt.append(xv)
        elif pid in _MAT_PHAI_IDS:
            mp.append(xv)
        elif pid in _MAY_TRAI_IDS:
            lmt.append(xv)
        elif pid in _MAY_PHAI_IDS:
            lmp.append(xv)

    flipped = set()
    if mt and mp and _mean(mt) >= _mean(mp):
        flipped.add("mattrai/matphai")
    if lmt and lmp and _mean(lmt) >= _mean(lmp):
        flipped.add("longmaytrai/longmayphai")
    return flipped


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
                by_group[r["group"].strip()].append(r)
                if r["occluded"].strip() == "1" and r["outside"].strip() == "1":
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

                flipped.update(_kiem_tra_dao_lr_nhom(grows))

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
    - nhay_diem (muc="tb"): tâm skeleton nhảy > 10% bề rộng hộp mặt giữa 2 frame liên tiếp
      (hỗ trợ nhảy 1 frame, đoạn ngắn 2-5 frame và frame đầu/cuối; dùng trung vị độ lệch điểm để không trùng diem_ngoai_hop).
    - thu_tu_doc (muc="thap"): vi phạm y_tb(mắt 14-29) < y_tb(mũi 10-13) < y_tb(miệng 30-49) (mức thấp để người mở video xem).
    """
    pad = 2.0
    max_jump_len = 5
    cam_theo_clip = {}
    for r in L.get("manifest", []):
        ten_file = r.get("file", "").strip()
        clip_id = ten_file[:-4] if ten_file.endswith(".mp4") else ten_file
        if clip_id:
            cam_theo_clip[clip_id] = r.get("camera", "").strip()

    for clip, frs in L["frames"].items():
        cam = cam_theo_clip.get(clip, "")
        ngoai_hop = {}
        thu_tu = {}
        frames_info = []
        dao_frames = set()

        for fr in frs:
            f = int(fr["frame"])
            rows = L["diem"].get((clip, f), [])
            by_group = defaultdict(list)
            for r in rows:
                by_group[r["group"].strip()].append(r)
            if any(_kiem_tra_dao_lr_nhom(grows) for grows in by_group.values()):
                dao_frames.add(f)

            pts = diem_dung_duoc(L, clip, f)
            fx1 = fr.get("face_x1", "").strip()
            fy1 = fr.get("face_y1", "").strip()
            fx2 = fr.get("face_x2", "").strip()
            fy2 = fr.get("face_y2", "").strip()
            if not (fx1 and fy1 and fx2 and fy2):
                frames_info.append((f, None, {}))
                continue

            x1, y1, x2, y2 = float(fx1), float(fy1), float(fx2), float(fy2)
            fw = x2 - x1
            if fw <= 0 or y2 <= y1:
                frames_info.append((f, None, {}))
                continue
            cx, cy = (x1 + x2) / 2.0, (y1 + y2) / 2.0

            # 1) Điểm nằm ngoài hộp mặt (có dung sai pad)
            rel_pts = {}
            out_pts = []
            for pid, (px, py) in pts.items():
                rel_pts[pid] = (px - cx, py - cy)
                margin = max(x1 - px, px - x2, y1 - py, py - y2, 0.0)
                if margin > pad:
                    out_pts.append((pid, margin))
            if out_pts:
                out_pts.sort(key=lambda item: (-item[1], item[0]))
                ngoai_hop[f] = out_pts
            frames_info.append((f, fw, rel_pts))

            # 3) Thứ tự dọc mắt < mũi < miệng theo tọa độ y ảnh (y tăng từ trên xuống)
            # Ngoại lệ hợp lệ đã nêu trong guideline: camera táp-lô khi ngửa mặt (head="up")
            # có thể làm mắt thấp hơn mũi trong ảnh, nhưng mũi vẫn phải trên miệng.
            ym = [pts[p][1] for p in range(14, 30) if p in pts]
            yn = [pts[p][1] for p in range(10, 14) if p in pts]
            yk = [pts[p][1] for p in range(30, 50) if p in pts]
            head = fr.get("head", "").strip()
            reasons = []
            if ym and yn and _mean(ym) >= _mean(yn):
                if not (cam == "taplo" and head == "up"):
                    reasons.append(f"y_mat({_mean(ym):.1f})>=y_mui({_mean(yn):.1f})")
            if yn and yk and _mean(yn) >= _mean(yk):
                reasons.append(f"y_mui({_mean(yn):.1f})>=y_mieng({_mean(yk):.1f})")
            if ym and yk and _mean(ym) >= _mean(yk):
                reasons.append(f"y_mat({_mean(ym):.1f})>=y_mieng({_mean(yk):.1f})")
            if reasons:
                thu_tu[f] = reasons

        # 2) Nhảy điểm: kiểm tra cả độ dịch chuyển tâm skeleton lẫn trung vị độ lệch từng điểm > 10% fw
        #    (để 1 điểm đơn lẻ văng ngoài hộp như diem_ngoai_hop không kích hoạt nhầm nhay_diem),
        #    loại trừ biên chuyển trạng thái dao_trai_phai, hỗ trợ nhảy 1 frame, đoạn 2-5 frame và biên clip.
        n_frames = len(frames_info)

        def sk_jump_ratio(i, j, ten_sk, ds_id):
            fi, fwi, pts_i = frames_info[i]
            fj, fwj, pts_j = frames_info[j]
            if not fwi or not fwj or fwi <= 0 or fwj <= 0:
                return 0.0
            if ten_sk in _LR_SKELETONS and (fi in dao_frames or fj in dao_frames):
                return 0.0
            common = [p for p in ds_id if p in pts_i and p in pts_j]
            if len(common) < max(2, len(ds_id) // 2):
                return 0.0
            fw_ref = (fwi + fwj) / 2.0
            ci = (_mean([pts_i[p][0] for p in common]), _mean([pts_i[p][1] for p in common]))
            cj = (_mean([pts_j[p][0] for p in common]), _mean([pts_j[p][1] for p in common]))
            centroid_r = math.hypot(cj[0] - ci[0], cj[1] - ci[1]) / fw_ref
            if centroid_r <= 0.10:
                return 0.0
            per_pt = [math.hypot(pts_j[p][0] - pts_i[p][0], pts_j[p][1] - pts_i[p][1]) / fw_ref for p in common]
            if statistics.median(per_pt) <= 0.10:
                return 0.0
            return centroid_r

        nhay = defaultdict(list)
        for ten_sk, ds_id in SKELETON.items():
            # Biên đầu clip (frame 0)
            if n_frames >= 3 and frames_info[1][0] - frames_info[0][0] == 1 and frames_info[2][0] - frames_info[1][0] == 1:
                r0 = sk_jump_ratio(0, 1, ten_sk, ds_id)
                if r0 > 0.0 and sk_jump_ratio(1, 2, ten_sk, ds_id) == 0.0:
                    nhay[frames_info[0][0]].append((ten_sk, r0))

            # Biên cuối clip (frame cuối)
            if (
                n_frames >= 3
                and frames_info[-1][0] - frames_info[-2][0] == 1
                and frames_info[-2][0] - frames_info[-3][0] == 1
            ):
                rl = sk_jump_ratio(n_frames - 2, n_frames - 1, ten_sk, ds_id)
                if rl > 0.0 and sk_jump_ratio(n_frames - 3, n_frames - 2, ten_sk, ds_id) == 0.0:
                    nhay[frames_info[-1][0]].append((ten_sk, rl))

            # Đoạn nhảy ở giữa clip (1 frame đơn lẻ hoặc đoạn ngắn 2..max_jump_len frame quay lại vị trí nền)
            idx = 1
            while idx < n_frames - 1:
                if frames_info[idx][0] - frames_info[idx - 1][0] != 1:
                    idx += 1
                    continue
                r_in = sk_jump_ratio(idx - 1, idx, ten_sk, ds_id)
                if r_in == 0.0:
                    idx += 1
                    continue

                matched_end = None
                r_out_best = 0.0
                limit = min(idx + max_jump_len, n_frames - 1)
                for end in range(idx, limit):
                    if frames_info[end + 1][0] - frames_info[end][0] != 1:
                        break
                    r_out = sk_jump_ratio(end, end + 1, ten_sk, ds_id)
                    if r_out > 0.0 and sk_jump_ratio(idx - 1, end + 1, ten_sk, ds_id) == 0.0:
                        matched_end = end
                        r_out_best = r_out
                        break

                if matched_end is not None:
                    ratio = (r_in + r_out_best) / 2.0
                    for k in range(idx, matched_end + 1):
                        nhay[frames_info[k][0]].append((ten_sk, ratio))
                    idx = matched_end + 2
                else:
                    idx += 1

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
