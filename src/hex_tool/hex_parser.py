import argparse


def decode_hex_code(code):
    value = int(code, 16)
    return value


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--hex-code", required=True)
    args = parser.parse_args()

    decimal_value = decode_hex_code(args.hex_code)

    print(decimal_value)
