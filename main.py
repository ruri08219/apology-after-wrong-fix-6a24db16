#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the chosen one-line apology to /output/entry.txt.

Entry for make.fun "The Apology After the Wrong Fix"
(u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16).
Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
not only white space, a single line.
"""

import hashlib
import os
import stat

LINE = "Sorry \u2014 I was so certain the bug was a typo that I renamed the database column; the typo is fine, but payroll now runs in ancient Greek."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, "entry.txt must be mode 0644"
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from written bytes"
    decoded = back.decode("utf-8")
    assert decoded == text, "read-back text differs from chosen line"
    print(len(text), "chars,", len(data), "bytes")
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("entry:", decoded)


if __name__ == "__main__":
    main()
