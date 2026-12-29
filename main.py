"""Write and verify the one-line pancake recipe."""

import hashlib, os, sys
from pathlib import Path

RECIPE = (
    "Whisk 125g flour, 2 tsp baking powder, 1 egg yolk and 170ml milk (3:4); "
    "fold in 1 whipped egg white, rest 10 min, cook medium-low, flip when "
    "bubbles pop, wipe the pan with butter paper between cakes."
)
EXACT_BYTES = 199
EXACT_SHA256 = "844a26dfb978a1cdf66333ed2c360fbb042f52eb73015268c017bd2f39dd85e4"


def output_path() -> Path:
    """Resolve $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(d) if d else Path("/output")) / "entry.txt"


def check_text(s: str) -> None:
    """Enforce single-line 1..200 gate."""
    if not s or s.strip() != s or "\n" in s or "\r" in s or len(s.splitlines()) != 1 or not (1 <= len(s) <= 200):
        raise ValueError("gate failed")


def check_bytes(b: bytes) -> None:
    """Enforce exact bytes and SHA-256."""
    if b.endswith((b"\n", b"\r")) or len(b) != EXACT_BYTES or hashlib.sha256(b).hexdigest() != EXACT_SHA256:
        raise ValueError("byte/hash mismatch")


def main() -> int:
    """Write and verify entry.txt."""
    try:
        dest = output_path()
        check_text(RECIPE)
        raw = RECIPE.encode("utf-8", "strict")
        check_bytes(raw)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        disk = dest.read_bytes()
        if disk != raw:
            raise ValueError("disk mismatch")
        check_bytes(disk)
        check_text(disk.decode("utf-8", "strict"))
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"ok: {dest} ({len(raw)}B, sha256={EXACT_SHA256})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
