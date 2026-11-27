#!/usr/bin/env python3
"""Encrypt a portal page into portal.json for the Maharef Studio site.

Usage: python3 tools/encrypt-portal.py portal-source.html portal.json

The format matches what index.html expects:
PBKDF2-SHA256 (310,000 iterations) -> AES-256-GCM.
Requires: pip install cryptography
"""
import base64
import getpass
import hashlib
import json
import os
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ITERATIONS = 310_000


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    code = getpass.getpass("Access code: ")
    if code != getpass.getpass("Repeat the code: "):
        sys.exit("The codes don't match.")
    if not code:
        sys.exit("The code can't be empty.")

    with open(src, "rb") as f:
        page = f.read()

    salt, iv = os.urandom(16), os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", code.encode(), salt, ITERATIONS, 32)
    ct = AESGCM(key).encrypt(iv, page, None)
    out = {
        "v": 1,
        "n": ITERATIONS,
        "s": base64.b64encode(salt).decode(),
        "i": base64.b64encode(iv).decode(),
        "c": base64.b64encode(ct).decode(),
    }

    # Check that the file opens again with the same code before saving it.
    check = AESGCM(hashlib.pbkdf2_hmac("sha256", code.encode(), salt, ITERATIONS, 32))
    assert check.decrypt(iv, ct, None) == page

    with open(dst, "w") as f:
        json.dump(out, f)
    print(f"Wrote {dst}")


if __name__ == "__main__":
    main()
