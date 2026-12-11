from hex_tool.hex_parser import decode_hex_code


def test_decimal_100000():
    result = decode_hex_code("0x0186a0")
    assert result == 100000


def test_decimal_1024():
    result = decode_hex_code("0x400")
    assert result == 1024


def test_decimal_0():
    result = decode_hex_code("0x0")
    assert result == 0

