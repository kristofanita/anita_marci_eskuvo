#!/usr/bin/env python3
"""Az eskuvoi_oldal.html titkositasa es beagyazasa az index.html-be.

Hasznalat:
    python3 titkosit.py            # bekeri a jelszot
    python3 titkosit.py JELSZO     # jelszo parameterkent

A szerkesztesi munkafolyamat:
    1. Szerkeszd az eskuvoi_oldal.html fajlt.
    2. Futtasd ezt a scriptet a belepesi jelszoval.
    3. A script az index.html-ben kicsereli a titkositott tartalmat.
"""
import base64
import getpass
import hashlib
import json
import os
import re
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.abspath(__file__))
ITERATIONS = 600000


def main() -> None:
    password = sys.argv[1] if len(sys.argv) > 1 else getpass.getpass('Belepesi jelszo: ')
    if not password:
        sys.exit('Hianyzo jelszo.')

    with open(os.path.join(ROOT, 'eskuvoi_oldal.html'), 'rb') as handle:
        plaintext = handle.read()

    salt = os.urandom(16)
    iv = os.urandom(12)
    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, ITERATIONS, 32)
    ciphertext = AESGCM(key).encrypt(iv, plaintext, None)

    payload = json.dumps({
        'salt': base64.b64encode(salt).decode(),
        'iv': base64.b64encode(iv).decode(),
        'iterations': ITERATIONS,
        'ciphertext': base64.b64encode(ciphertext).decode(),
    })

    index_path = os.path.join(ROOT, 'index.html')
    with open(index_path, encoding='utf8') as handle:
        index_html = handle.read()

    pattern = r'(<script id="encrypted-page" type="application/json">).*?(</script>)'
    updated, count = re.subn(pattern, lambda m: m.group(1) + payload + m.group(2), index_html, flags=re.S)
    if count != 1:
        sys.exit('Nem talalhato az encrypted-page blokk az index.html-ben.')

    with open(index_path, 'w', encoding='utf8') as handle:
        handle.write(updated)

    # Ellenorzes: visszafejtes ugyanazzal a jelszoval.
    check = AESGCM(key).decrypt(iv, ciphertext, None)
    assert check == plaintext
    print(f'Kesz: index.html frissitve ({len(ciphertext)} bajt titkositott tartalom).')


if __name__ == '__main__':
    main()
