"""This program writes one funniest printer excuse line to entry.txt for a make.fun contest entry."""

import os
import pathlib

MAX_CHARS = 160
ENTRY_TEXT = "The printer isn't broken \u2014 it's holding your document hostage until someone finally replaces the cyan cartridge it has been politely requesting since March."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
# Final excuse line verified at 156 of 160 characters on 2026-12-10.
