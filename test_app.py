from app import HOC_PHI, lop, dang_ky, xem_lop, chuyen_lop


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


def test_chuyen_lop():
    reset_du_lieu()
    dang_ky("L01", "SV01")
    dang_ky("L03", "SV02")
    dang_ky("L03", "SV03")

    assert chuyen_lop("SV01", "L01", "L03") is False
    assert "SV01" in lop[0]["ds_sv"]

    assert chuyen_lop("SV01", "L99", "L02") is False
    assert chuyen_lop("SV01", "L01", "L99") is False
    assert chuyen_lop("SV99", "L01", "L02") is False
    assert chuyen_lop("SV01", "L01", "L01") is False

    assert chuyen_lop("SV01", "L01", "L02") is True
    assert "SV01" not in lop[0]["ds_sv"]
    assert "SV01" in lop[1]["ds_sv"]
    print("PASS: test_chuyen_lop")


if __name__ == "__main__":
    test_dang_ky()
    test_xem_lop()
    test_chuyen_lop()