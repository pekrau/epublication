"Various utility functions."

import string
import unicodedata

# NOTE: Blank is not considered safe.
SAFE_CHARACTERS = set(string.ascii_letters + string.digits + "-_")


def safe(s):
    "Make string safe: convert to ASCII and replace non-safe characters with '-'."
    s = unicodedata.normalize("NFKD", s).encode("ASCII", "ignore").decode("utf-8")
    return "".join([c if c in SAFE_CHARACTERS else "-" for c in s])
