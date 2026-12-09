"""qc_dms.py — Module QC DMS Sự kiện, EAR, MAR & Kịch bản.

Phụ trách: Vũ Duy Khanh (@o0DzeroK0o · 2A202603142).
Lưu ý: Chỉ sửa file này ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

import statistics
from collections import Counter

from cabin_chuan import GIA_TRI, SO_FRAME_TOI_THIEU, SU_KIEN, ear_mat, mar


NHAN_SU_KIEN = {
    "eyes_closed": ("eye", "closed"),
    "yawn": ("mouth", "yawn"),
    "phone": ("gaze", "phone"),
}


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
    for clip, frs in L["frames"].items():
        khoang = {ten: [] for ten in SU_KIEN}
        for e in L["events"].get(clip, []):
            ten = e["event"]
            s, t = int(e["start"]), int(e["end"])
            if ten not in NHAN_SU_KIEN:
                flag("dms", clip, f"{min(s,t)}-{max(s,t)}", "gia_tri_khong_hop_le",
                     "cao", "DMS", f"events.csv: event={ten!r}")
                continue
            if t < s:
                continue
            khoang[ten].append((s, t))
            if t - s + 1 < SO_FRAME_TOI_THIEU[ten]:
                continue

            cot, nhan = NHAN_SU_KIEN[ten]
            doan = [r[cot] for r in frs if s <= int(r["frame"]) <= t]
            if ten == "eyes_closed":
                lech = "open" in doan
                chi_tiet = f"{doan.count('open')} frame eye=open trong eyes_closed"
            else:
                so_khop = doan.count(nhan)
                lech = 2 * so_khop < len(doan)
                chi_tiet = f"{so_khop}/{len(doan)} frame {cot}={nhan} trong {ten}"
            if lech:
                flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS", chi_tiet)

        for ten, (cot, nhan) in NHAN_SU_KIEN.items():
            doan_nhan = gop_frame(int(r["frame"]) for r in frs if r[cot] == nhan)
            for s, t in doan_nhan:
                dai = t - s + 1
                if dai < SO_FRAME_TOI_THIEU[ten]:
                    continue
                so_phu = sum(any(a <= f <= b for a, b in khoang[ten]) for f in range(s, t + 1))
                if 2 * so_phu < dai:
                    flag("dms", clip, f"{s}-{t}", "frame_thieu_su_kien", "cao", "DMS",
                         f"{cot}={nhan}: sự kiện {ten} phủ {so_phu}/{dai} frame")

            da_xep = sorted(khoang[ten])
            for i, (s, t) in enumerate(da_xep):
                for a, b in da_xep[i + 1:]:
                    if a > t:
                        break
                    flag("dms", clip, f"{a}-{min(t,b)}", "chong_lan", "cao", "DMS",
                         f"{ten}: hai khoảng {s}-{t} và {a}-{b} giao nhau")

        sai = {}
        for r in frs:
            loi = [f"{cot}={r[cot]!r}" for cot, tap in GIA_TRI.items() if r[cot] not in tap]
            if loi:
                sai[int(r["frame"])] = loi
        for s, t in gop_frame(sai):
            vi_du = ", ".join(sai[s])
            flag("dms", clip, f"{s}-{t}", "gia_tri_khong_hop_le", "cao", "DMS",
                 f"frames.csv: nhãn ngoài tập cho phép; frame {s}: {vi_du}")


def todo4_dms_ear(L, flag):
    """TODO-4 (DMS x Bài 3 · EAR theo từng clip, không dùng ngưỡng cứng 0.2).

    - Tính ear_mat(diem_dung_duoc(L, clip, frame), mat) riêng cho "mattrai" và "matphai".
    - Ngưỡng mắt mở của mỗi mắt = 0.45 * median(EAR các frame eye == "open" của chính clip đó).
    - Cờ đoạn >= 5 frame liên tiếp có eye == "open" nhưng EAR < ngưỡng.
    - Mẹo Precision: Nếu mattrai và matphai cùng báo trên đoạn giao nhau, gộp thành 1 cờ "ear_vs_nhan".
    """
    for clip, frs in L["frames"].items():
        mat_mo = [(int(r["frame"]), diem_dung_duoc(L, clip, int(r["frame"])))
                  for r in frs if r["eye"] == "open"]
        khoang = []
        for mat in ("mattrai", "matphai"):
            ear = {f: ear_mat(diem, mat) for f, diem in mat_mo}
            nen = [v for v in ear.values() if v is not None]
            if not nen:
                continue
            nguong = 0.45 * statistics.median(nen)
            for s, t in gop_frame(f for f, v in ear.items() if v is not None and v < nguong):
                if t - s + 1 >= 5:
                    khoang.append((s, t, f"{mat} {s}-{t}: EAR < {nguong:.3f}"))

        # Hai mắt phải đạt 5 frame riêng trước khi hợp nhất khoảng giao nhau.
        gop = []
        for s, t, mo_ta in sorted(khoang):
            if gop and s <= gop[-1][1]:
                gop[-1][1] = max(gop[-1][1], t)
                gop[-1][2].append(mo_ta)
            else:
                gop.append([s, t, [mo_ta]])
        for s, t, mo_ta in gop:
            flag("dms", clip, f"{s}-{t}", "ear_vs_nhan", "cao", "DMS × Bài 3",
                 "eye=open; " + "; ".join(mo_ta))


def tuychon_dms_mar_kich_ban(L, flag):
    """(+) Điểm cộng MAR & đối chiếu kịch bản.

    - mar_vs_nhan: MAR cao (vượt ngưỡng so với nền mouth == "closed") >= 10 frame liên tiếp
      nhưng mouth != "yawn" -> flag("dms", clip, f"{s}-{t}", "mar_vs_nhan", "tb", "DMS x Bài 3", ...).
    - lech_kich_ban: đối chiếu số sự kiện hợp lệ của clip với L["kich_ban"][scenario]["su_kien_ky_vong"].
      Cờ cấp clip bắt buộc để vi_tri = "" (chuỗi rỗng).
    """
    kich_ban_theo_file = {r["file"]: r["scenario"] for r in L["manifest"]}
    for clip, frs in L["frames"].items():
        gia_tri = [(int(r["frame"]), r["mouth"], mar(diem_dung_duoc(L, clip, int(r["frame"]))))
                   for r in frs]
        nen = [v for _, nhan, v in gia_tri if nhan == "closed" and v is not None]
        nguong = max(0.45, 3 * statistics.median(nen)) if nen else 0.45
        mo_cao = (f for f, nhan, v in gia_tri if nhan != "yawn" and v is not None and v > nguong)
        for s, t in gop_frame(mo_cao):
            if t - s + 1 >= 10:
                flag("dms", clip, f"{s}-{t}", "mar_vs_nhan", "tb", "DMS × Bài 3",
                     f"MAR > {nguong:.3f} trong {t-s+1} frame có mouth khác yawn")

        scenario = kich_ban_theo_file.get(clip + ".mp4")
        if scenario not in L["kich_ban"]:
            continue
        mong_doi = Counter()
        yeu_cau = L["kich_ban"][scenario]["su_kien_ky_vong"].strip()
        if yeu_cau and yeu_cau != "-":
            for muc in yeu_cau.split(";"):
                ten, so = muc.split("=")
                mong_doi[ten.strip()] = int(so)
        thuc_te = Counter()
        for e in L["events"].get(clip, []):
            ten = e["event"]
            dai = int(e["end"]) - int(e["start"]) + 1
            if ten in SU_KIEN and dai >= SO_FRAME_TOI_THIEU[ten]:
                thuc_te[ten] += 1
        if thuc_te != mong_doi:
            flag("dms", clip, "", "lech_kich_ban", "tb", "Ô 1 × DMS",
                 f"{scenario}: kỳ vọng {yeu_cau}, đếm được {dict(thuc_te)}")
