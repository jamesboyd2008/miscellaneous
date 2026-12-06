#!/usr/bin/env python3
"""Generate and print a secure random password."""

import argparse
import secrets
import string


def generate_password(length: int = 16, use_symbols: bool = True) -> str:
    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+[]{};:,.?"

    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        # Make sure it has at least one lowercase, uppercase and digit (and symbol if enabled)
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)
                and (not use_symbols or any(not c.isalnum() for c in password))):
            return password


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a secure random password.")
    parser.add_argument("-l", "--length", type=int, default=16, help="password length (default: 16)")
    parser.add_argument("--no-symbols", action="store_true", help="letters and digits only")
    args = parser.parse_args()

    if args.length < 4:
        parser.error("length must be at least 4")

    print(generate_password(args.length, not args.no_symbols))


if __name__ == "__main__":
    main()