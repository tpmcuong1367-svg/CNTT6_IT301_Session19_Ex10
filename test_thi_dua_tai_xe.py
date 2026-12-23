import time
from thi_dua_tai_xe import valid_drivers, rank_drivers, board

DU_LIEU = [
    ("TX204", "Minh", 52, 4.8),
    ("TX117", "Khang", 61, 4.9),
    ("TX098", "Hưng", 61, 4.9),
    ("TX309", "Lan", 70, 4.7),
    ("TX221", "Yến", 40, 4.5),
    ("TX150", "Minh", 52, 4.8),
    ("TX999", "Tâm", 30, 5.5),
]


def test_thi_dua_ba_tang():
    hop_le, _ = valid_drivers(DU_LIEU)
    assert rank_drivers(hop_le, "thi_dua") == ["TX098", "TX117", "TX150", "TX204", "TX309", "TX221"]
    assert board(DU_LIEU, "thi_dua", 4) == [
        "1. TX098 Hưng 4.9 điểm, 61 chuyến",
        "2. TX117 Khang 4.9 điểm, 61 chuyến",
        "3. TX150 Minh 4.8 điểm, 52 chuyến",
        "4. TX204 Minh 4.8 điểm, 52 chuyến",
        "Bỏ qua TX999: điểm 5.5",
    ]


def test_danh_ba_hai_luot():
    hop_le, _ = valid_drivers(DU_LIEU)
    assert rank_drivers(hop_le, "danh_ba") == ["TX221", "TX150", "TX204", "TX309", "TX117", "TX098"]


def test_ban_ghi_loi_theo_thu_tu_ban_dau():
    du_lieu = [("TX888", "A", -2, 4.0), ("TX001", "B", 5, 4.0), ("TX999", "C", 3, 5.5), ("TX777", "D", -1, 6)]
    hop_le, thong_bao = valid_drivers(du_lieu)
    assert hop_le == [("TX001", "B", 5, 4.0)]
    assert thong_bao == ["Bỏ qua TX888: số chuyến -2", "Bỏ qua TX999: điểm 5.5", "Bỏ qua TX777: điểm 6"]


def test_quy_tac_va_k():
    assert board(DU_LIEU, "  THI_DUA ", 1) == ["1. TX098 Hưng 4.9 điểm, 61 chuyến", "Bỏ qua TX999: điểm 5.5"]
    assert board(DU_LIEU, "doanh thu", 3) == ["Quy tắc không hợp lệ: doanh thu"]
    assert board(DU_LIEU, "thi_dua", 0) == ["Bỏ qua TX999: điểm 5.5"]
    assert len(board(DU_LIEU, "danh_ba", 99)) == 7
    assert rank_drivers(DU_LIEU, "doanh thu") == "Quy tắc không hợp lệ: doanh thu"


def test_khong_sua_du_lieu():
    ban_dau = list(DU_LIEU)
    board(DU_LIEU, "thi_dua", 3)
    board(DU_LIEU, "danh_ba", 3)
    rank_drivers(DU_LIEU, "danh_ba")
    assert DU_LIEU == ban_dau


def test_5000_tai_xe():
    du_lieu = [("TX%04d" % i, "Ten" + str(i % 50), i % 90, (i % 51) / 10) for i in range(5000)]
    bat_dau = time.perf_counter()
    ket_qua = rank_drivers(du_lieu, "danh_ba")
    assert time.perf_counter() - bat_dau < 1
    assert len(ket_qua) == 5000
