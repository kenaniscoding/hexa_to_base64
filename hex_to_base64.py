import argparse
import base64
import sys

def hex_to_psn_account_id(hex_id):
    raw_bytes = bytes.fromhex(hex_id)
    reversed_bytes = raw_bytes[::-1]
    return base64.b64encode(reversed_bytes).decode("ascii")


parser = argparse.ArgumentParser(add_help=False)

parser.add_argument(
    "-h",
    "--hex",
    required=True,
    help="Apollo Account ID in hexadecimal format"
)

parser.add_argument(
    "--help",
    "-help",
    action="help",
    help="""
    This program converts 16 hexadecimal characters to a base64.
    Sample: 
    python hex_to_base64.py -h a1b2c3d4e5f60789
    """
)

args = parser.parse_args()

try:
    if len(args.hex) != 16:
        raise ValueError("Account ID must be exactly 16 hexadecimal characters.")

    result = hex_to_psn_account_id(args.hex)
    print("Account ID in base64:")
    print(result)

except ValueError as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)

