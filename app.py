HOC_PHI = 40000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False

def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        print(f"{item['ma']} - {item['ten']}: {so_sv}/{item['si_so']} sinh viên")
        tong_hoc_phi += so_sv * HOC_PHI
    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if lop_cu == lop_moi:
        return False

    obj_cu = None
    obj_moi = None
    for item in lop:
        if item["ma"] == lop_cu:
            obj_cu = item
        elif item["ma"] == lop_moi:
            obj_moi = item

    if obj_cu is None or obj_moi is None:
        return False
    if ma_sv not in obj_cu["ds_sv"]:
        return False
    if len(obj_moi["ds_sv"]) >= obj_moi["si_so"] or ma_sv in obj_moi["ds_sv"]:
        return False

    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")