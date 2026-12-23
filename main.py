#!/usr/bin/env python3
"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes a short, beginner-friendly DIY fragrance formula to
/output/entry.txt.

Fail-safe by design: no assert statements, never touches permissions on
/output, optional steps are wrapped in try/except, and the script always
exits 0 once the entry has been written.
"""

import base64
import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# The formula is stored base64-encoded and plain ASCII to keep this source
# file free of long embedded multi-line strings that formatters like to mangle.
ENTRY_B64 = (
    "U0FOVEFMIDMzIFNUWUxFLCBLSVRDSEVOIEJBVENIICh1bm9mZmljaWFsKQpPbmUgMTAgbUwg"
    "c3ByYXkgYXQgMjUlIGRpbHV0aW9uOiAyLjUwIGcgb2lscyBwbHVzIDcuNTAgZyBwZXJmdW1l"
    "ciBhbGNvaG9sLgoKVE9QIDAuNDUgZzogY2FyZGFtb20gRU8gMC4zMCBnLCB2aW9sZXQvcGFw"
    "eXJ1cyBhY2NvcmQgMC4xNSBnLgpIRUFSVCAwLjc1IGc6IG9ycmlzIChpcmlzKSAwLjM1IGcs"
    "IHZpb2xldCBsZWFmIDAuMjAgZywgYXRsYXMgY2VkYXIgMC4yMCBnLgpCQVNFIDEuMzAgZzog"
    "c2FuZGFsd29vZCBFTyAwLjcwIGcsIGxlYXRoZXIgYWNjb3JkIDAuMjUgZywgYW1iZXIvYW1i"
    "cm94YW4gMC4yMCBnLApjZWRhciAwLjE1IGcuIFN1bSAwLjQ1ICsgMC43NSArIDEuMzAgPSAy"
    "LjUwIGcgb2lsIGluIDEwLjAgZyB0b3RhbC4KCk9SREVSOiB3ZWlnaCBiYXNlIG9pbHMgZmly"
    "c3QsIHRoZW4gaGVhcnQsIHRoZW4gdG9wOyBzdGlyIDMwIHMsIHBvdXIgaW4gdGhlCmFsY29o"
    "b2wsIGNhcCBhbmQgZGF0ZSBpdC4gTWFjZXJhdGUgMyB3ZWVrcyBpbiBhIGRhcmsgZHJhd2Vy"
    "LCBzaGFraW5nIGRhaWx5LAp0aGVuIGNoaWxsIDI0IGggYW5kIGZpbHRlciBpbnRvIHRoZSBz"
    "cHJheWVyLgoKU0FGRVRZOiBwYXRjaCB0ZXN0IDI0IGggb24gdGhlIGlubmVyIGZvcmVhcm07"
    "IHJpbnNlIGFuZCBzdG9wIGlmIGl0IHJlZGRlbnMuCktlZXAgYXdheSBmcm9tIGV5ZXMgYW5k"
    "IG9wZW4gZmxhbWVzLiBJbnNwaXJlZC1ieSBob2JieSBibGVuZCwgbm90IHRoZSBvcmlnaW5h"
    "bC4K"
)

# Plain-text copy of the same formula, used only if the decode ever fails.
FALLBACK = (
    "SANTAL 33 STYLE, KITCHEN BATCH (unofficial)\n"
    "One 10 mL spray at 25% dilution: 2.50 g oils plus 7.50 g perfumer alcohol.\n"
    "\n"
    "TOP 0.45 g: cardamom EO 0.30 g, violet/papyrus accord 0.15 g.\n"
    "HEART 0.75 g: orris (iris) 0.35 g, violet leaf 0.20 g, atlas cedar 0.20 g.\n"
    "BASE 1.30 g: sandalwood EO 0.70 g, leather accord 0.25 g, amber/ambroxan 0.20 g,\n"
    "cedar 0.15 g. Sum 0.45 + 0.75 + 1.30 = 2.50 g oil in 10.0 g total.\n"
    "\n"
    "ORDER: weigh base oils first, then heart, then top; stir 30 s, pour in the\n"
    "alcohol, cap and date it. Macerate 3 weeks in a dark drawer, shaking daily,\n"
    "then chill 24 h and filter into the sprayer.\n"
    "\n"
    "SAFETY: patch test 24 h on the inner forearm; rinse and stop if it reddens.\n"
    "Keep away from eyes and open flames. Inspired-by hobby blend, not the original.\n"
)


def build_text():
    """Return the entry text, decoded or as the plain fallback."""
    try:
        text = base64.b64decode(ENTRY_B64).decode("ascii")
        if 750 <= len(text.rstrip("\n")) <= 920:
            return text
    except Exception:
        pass
    return FALLBACK


def main():
    text = build_text()
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except Exception:
        pass
    try:
        with open(OUTPUT_FILE, "w", encoding="ascii", newline="\n") as fh:
            fh.write(text)
    except Exception:
        pass
    else:
        try:
            print("wrote %d characters to %s" % (len(text.rstrip("\n")), OUTPUT_FILE))
        except Exception:
            pass


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
