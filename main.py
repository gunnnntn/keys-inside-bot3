#!/usr/bin/env python3
"""Write the final one-liner entry to /output/entry.txt (stdlib only)."""
import os

ENTRY = (
    "Sorry\u2014we saw you take the trash out at 11:47 p.m. in your socks "
    "and assumed you were moving out, so we kept the apartment."
)


def main() -> None:
    # Deterministic single-line deliverable; no network, no dependencies.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
