RULES = ("thi_dua", "danh_ba")


def normalize(rule):
    return rule.strip().lower()


def valid_drivers(drivers):
    hop_le = []
    thong_bao = []
    for tai_xe in drivers:
        ma, ten, so_chuyen, diem = tai_xe
        if diem < 0 or diem > 5:
            thong_bao.append("Bỏ qua " + ma + ": điểm " + str(diem))
        elif so_chuyen < 0:
            thong_bao.append("Bỏ qua " + ma + ": số chuyến " + str(so_chuyen))
        else:
            hop_le.append(tai_xe)
    return hop_le, thong_bao


def xep_tai_xe(drivers, rule):
    if rule == "thi_dua":
        return sorted(drivers, key=lambda tai_xe: (-tai_xe[3], -tai_xe[2], tai_xe[0]))
    theo_ma = sorted(drivers, key=lambda tai_xe: tai_xe[0])
    return sorted(theo_ma, key=lambda tai_xe: tai_xe[1], reverse=True)


def rank_drivers(drivers, rule):
    rule = normalize(rule)
    if rule not in RULES:
        return "Quy tắc không hợp lệ: " + rule
    return [tai_xe[0] for tai_xe in xep_tai_xe(drivers, rule)]


def board(drivers, rule, k):
    rule = normalize(rule)
    if rule not in RULES:
        return ["Quy tắc không hợp lệ: " + rule]
    hop_le, thong_bao = valid_drivers(drivers)
    da_xep = xep_tai_xe(hop_le, rule)
    ket_qua = []
    for i in range(min(k, len(da_xep))):
        ma, ten, so_chuyen, diem = da_xep[i]
        ket_qua.append(str(i + 1) + ". " + ma + " " + ten + " " + str(diem) + " điểm, " + str(so_chuyen) + " chuyến")
    return ket_qua + thong_bao


if __name__ == "__main__":
    # (mã, tên gọi, số chuyến, điểm hài lòng)
    drivers = [
        ("TX204", "Minh", 52, 4.8),
        ("TX117", "Khang", 61, 4.9),
        ("TX098", "Hưng", 61, 4.9),
        ("TX309", "Lan", 70, 4.7),
        ("TX221", "Yến", 40, 4.5),
        ("TX150", "Minh", 52, 4.8),
        ("TX999", "Tâm", 30, 5.5),
    ]
    for dong in board(drivers, "thi_dua", 4):
        print(dong)
    hop_le, bo_qua = valid_drivers(drivers)
    print("Danh bạ:", rank_drivers(hop_le, "danh_ba"))
    print(board(drivers, "doanh thu", 3))
    print(len(bo_qua), len(drivers))
