from app import lop, dang_ky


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


if __name__ == "__main__":
    test_dang_ky()