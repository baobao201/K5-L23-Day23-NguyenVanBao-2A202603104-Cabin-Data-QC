"""qc_hoso.py — Module QC Hồ sơ (Ô 1, Ô 2, Ô 3).

Phụ trách: Hồ Trung Kiên (@TrungKien0905 · 2A202603090).
Lưu ý: Chỉ sửa file này và ket-qua/prompt_ai.md ở Giai đoạn 1; KHÔNG import kiem_cabin.
Hàm flag có chữ ký: flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet).
"""

import re
from collections import Counter, defaultdict

# Đổi thành True ngay khi bạn cài đặt xong hoso_danh_tinh_chuan() để thay thế hoso_danh_tinh_co_ban() (tránh bẫy "GPS tắt")
DA_LAM_DANH_TINH = True

# Đổi thành True ngay khi bạn cài đặt xong todo1_hoso_phieu() để tự động tắt hoso_thieu_phieu_co_ban() trong main()
DA_LAM_TODO1 = True

_O_TICK_PHIEU = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")
_RE_TEN_CHUAN = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+")
_RE_TU_GPS = re.compile(r"(?i)\bgps\b")
_RE_TOA_DO = re.compile(r"-?\d{1,2}\.\d{3,}\s*,\s*-?\d{2,3}\.\d{3,}")
_HO_VIET = (
    r"(?:nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly|"
    r"dinh|trinh|doan|truong|mai|cao|ta|luu|lam|chau|ha|to|quach|phung|vuong)"
)
_RE_TEN_NANG_CAO = re.compile(
    rf"(?<![A-Za-z0-9]){_HO_VIET}[._-][a-z]{{2,}}(?:[._-][a-z]{{2,}})?(?![A-Za-z0-9])"
)
_RE_BIEN_SO = re.compile(r"\b\d{2}[A-Z]{1,2}-\d{3}(?:\.\d{2}|\d{2})\b")


def hoso_danh_tinh_chuan(L, flag):
    """Thay thế hoso_danh_tinh_co_ban để tránh bẫy 'GPS tắt' (gps_bay).

    - phan = "hoso", doi_tuong = r["file"], vi_tri = "file" hoặc "ghi_chu", muc = "cao", bai = "Ô 2".
    - quy_tac = "danh_tinh_ten": khớp tên thật dạng Ho_Ten ([A-Z][a-z]+_[A-Z][a-z]+).
    - quy_tac = "danh_tinh_gps": có chữ GPS/gps VÀ có cặp tọa độ số thực (vd: 10.7769,106.7009).
      Không cờ chuỗi chỉ có chữ 'GPS tắt' mà không có tọa độ!
    """
    for r in L["manifest"]:
        f = r["file"]
        for col in ("file", "ghi_chu"):
            val = r.get(col, "")
            if not val:
                continue
            if _RE_TEN_CHUAN.search(val):
                flag("hoso", f, col, "danh_tinh_ten", "cao", "Ô 2",
                     f"cột {col} chứa tên dạng Ho_Ten: {val}")
            if _RE_TU_GPS.search(val) and _RE_TOA_DO.search(val):
                flag("hoso", f, col, "danh_tinh_gps", "cao", "Ô 2",
                     f"cột {col} chứa tọa độ GPS: {val}")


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
    for r in L["manifest"]:
        if r["source"] != "real":
            continue
        f = r["file"]
        cid = r["consent_id"].strip()
        if not cid:
            flag("hoso", f, "consent_id", "thieu_phieu", "cao", "Ô 2",
                 f"clip thật ({r['person_id']}) chưa có consent_id")
            continue
        if cid not in L["phieu"]:
            flag("hoso", f, "consent_id", "phieu_khong_ton_tai", "cao", "Ô 2",
                 f"mã phiếu {cid} không tồn tại trong phieu_dong_y.csv")
            continue
        p = L["phieu"][cid]
        if p["person_id"] != r["person_id"]:
            flag("hoso", f, "consent_id", "phieu_sai_nguoi", "cao", "Ô 2",
                 f"phiếu {cid} thuộc {p['person_id']}, không khớp {r['person_id']}")
            continue
        ly_do = []
        thieu_muc = [k for k in _O_TICK_PHIEU if p.get(k, "").strip() != "1"]
        if thieu_muc:
            ly_do.append("thiếu tick " + ",".join(thieu_muc))
        if p.get("nguoi_tick", "").strip() != "nguoi_tham_gia":
            ly_do.append(f"nguoi_tick={p.get('nguoi_tick', '').strip()}")
        if p.get("trang_thai", "").strip() != "hieu_luc":
            ly_do.append(f"trang_thai={p.get('trang_thai', '').strip()}")
        if ly_do:
            flag("hoso", f, "consent_id", "phieu_khong_hop_le", "cao", "Ô 2",
                 f"phiếu {cid} không hợp lệ ({'; '.join(ly_do)})")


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
    tap_cua_nguoi = defaultdict(set)
    dem_ma_tran = Counter()

    for r in L["manifest"]:
        f = r["file"]
        pid = r["person_id"]
        split = L["chia_tap"].get(f, "")
        if split:
            tap_cua_nguoi[pid].add(split)
        if r["source"] != "real":
            if split == "test":
                flag("hoso", f, "split", "synth_trong_test", "cao", "Ô 3",
                     f"dữ liệu {r['source']} nằm trong tập test")
        else:
            nguoi = L["nguoi"].get(pid)
            if nguoi:
                dem_ma_tran[(nguoi["phu_kien"], r["light"])] += 1

    for pid, splits in sorted(tap_cua_nguoi.items()):
        if "train" in splits and "test" in splits:
            flag("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 3",
                 f"{pid} có dữ liệu ở cả tập train và test")

    muc_tieu = L["muc_tieu"]["muc_tieu_moi_o"]
    for pk in L["muc_tieu"]["hang"]:
        for lt in L["muc_tieu"]["cot"]:
            so_clip = dem_ma_tran[(pk, lt)]
            if so_clip < muc_tieu:
                flag("hoso", "ma_tran", f"{pk}|{lt}", "o_thieu", "tb", "Ô 1",
                     f"ô {pk} × {lt}: {so_clip} clip thật < mục tiêu {muc_tieu}")


def tuychon_danh_tinh_nang_cao(L, flag):
    """(+) Điểm cộng Danh tính nâng cao (xét trên cột "file" và "ghi_chu" của manifest).

    - danh_tinh_ten_nang_cao: tên viết thường nối bằng '.' / '_' / '-' (vd: tran.thi.binh_...), tránh trùng Ho_Ten đã bắt.
    - danh_tinh_gps_nang_cao: cặp tọa độ số thực nhưng KHÔNG có chữ GPS/gps.
    - danh_tinh_bien_so: biển số xe kiểu Việt Nam (vd: 30A-512.34).
    """
    for r in L["manifest"]:
        f = r["file"]
        for col in ("file", "ghi_chu"):
            val = r.get(col, "")
            if not val:
                continue
            if not _RE_TEN_CHUAN.search(val):
                m_ten = _RE_TEN_NANG_CAO.search(val)
                if m_ten:
                    flag("hoso", f, col, "danh_tinh_ten_nang_cao", "cao", "Ô 2",
                         f"cột {col} chứa tên viết thường ({m_ten.group(0)}): {val}")
            if _RE_TOA_DO.search(val) and not _RE_TU_GPS.search(val):
                flag("hoso", f, col, "danh_tinh_gps_nang_cao", "cao", "Ô 2",
                     f"cột {col} chứa tọa độ không kèm chữ GPS: {val}")
            m_bs = _RE_BIEN_SO.search(val)
            if m_bs:
                flag("hoso", f, col, "danh_tinh_bien_so", "cao", "Ô 2",
                     f"cột {col} chứa biển số xe ({m_bs.group(0)}): {val}")
