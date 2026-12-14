from app import HOC_PHI, lop, dang_ky, xem_lop


def reset_du_lieu():
    for item in lop:
        item["ds_sv"].clear()


def test_dang_ky():
    reset_du_lieu()
    assert dang_ky("L01", "SV01") is True
    assert dang_ky("L01", "SV01") is False
    assert dang_ky("L01", "SV02") is True
    assert dang_ky("L01", "SV03") is False
    assert dang_ky("L99", "SV04") is False
    print("PASS: test_dang_ky")


def test_xem_lop():
    reset_du_lieu()
    assert xem_lop() == 0
    dang_ky("L01", "SV01")
    dang_ky("L02", "SV02")
    dang_ky("L02", "SV03")
    assert xem_lop() == 3 * HOC_PHI
    print("PASS: test_xem_lop")


if __name__ == "__main__":
    test_dang_ky()
    test_xem_lop() 