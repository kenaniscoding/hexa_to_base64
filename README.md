# Hex to Base64 Converter

A simple Python command-line utility that converts a 16-character hexadecimal Apollo PS4 Account ID into its Base64 representation for use with Chiaki / Chiaki-ng.

## Features

- Converts hexadecimal Account IDs to Base64.
- Reverses byte order (little-endian conversion).
- Accepts input through command-line arguments.
- Validates the hexadecimal input.
- Provides built-in help and usage instructions.

## Requirements

- Python 3.6+
- No external dependencies.

## Usage

Run the program using:

```bash
python hex_to_base64.py -h <hex_account_id>
```

### Example

```bash
python hex_to_base64.py -h a1b2c3d4e5f60789 
```

Output:

```text
sTIEVkD1w2I=
```

### Help

Display the help information:

```bash
python hex_to_base64.py --help
```

## How It Works

The program performs three operations:

1. **Hexadecimal decoding** – Converts the hexadecimal string into raw bytes.
2. **Byte reversal** – Reverses the byte order to match the expected little-endian representation.
3. **Base64 encoding** – Encodes the resulting bytes into a Base64 string.


## Disclaimer

This is an unofficial utility for converting Apollo PS4 Account IDs into Base64 format. It is not affiliated with PlayStation, Sony, Apollo Save Tool, or Chiaki.

Use only Account IDs associated with consoles and accounts you are authorized to access.

