# hex-tool 

hex-tool converts a hexadecimal number into a decimal number.
For example, `0x400` becomes `1024`.

## Why hex-tool

Ethereum writes numbers as hex text. Its JSON-RPC API uses the shortest form, such as `0x400`, and its test fixtures pad numbers with zeros, such as `0x0186a0`. hex-tool reads both forms and prints the number in decimal.

## Requirements 
- [uv](https://docs.astral.sh/uv/)
- Python 3.12 or newer. If it is missing, uv installs it for you.



## Install
```
git clone https://github.com/Roayt/hex-tool.git
cd hex-tool
uv sync
```

## Usage
Pass the hex value with `--hex-code`:

```
uv run python -m hex_tool.hex_parser --hex-code 0x400
```

Output:

```
1024
```

The `0x` prefix is optional, and the number can have any number of digits.

## Tests

The tests check three values: a zero-padded number (`0x0186a0`), a number in the shortest form (`0x400`), and zero (`0x0`).

```
uv run pytest
```

## License

MIT. See [LICENSE](LICENSE).