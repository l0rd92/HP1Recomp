"""Extract the secondary executable from the prepared SLUS-01415 data track."""

import argparse
import hashlib
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("track", type=Path, help="prepared MODE2/2352 .bin file")
    args = parser.parse_args()
    # Canonical ISO9660 extent and digest documented in docs/phase2-disc.md.
    remaining = 432128
    data = bytearray()
    with args.track.open("rb") as track:
        track.seek(52 * 2352)
        while remaining:
            sector = track.read(2352)
            if len(sector) != 2352:
                parser.error("Incomplete data track.")
            count = min(2048, remaining)
            data.extend(sector[24:24 + count])
            remaining -= count
    if hashlib.sha256(data).hexdigest() != "3335dc9d6f0078bd683f6c5baa37cc21700b326fe72d2910652c5a6c1d39fa5f":
        parser.error("US.GAM did not match the supported USA edition.")
    dest = args.track.parent / "US.GAM"
    if dest.exists():
        if dest.read_bytes() != data:
            parser.error("A different US.GAM already exists; leaving it untouched.")
    else:
        with dest.open("xb") as out:
            out.write(data)
    print(f"Verified {dest}")


if __name__ == "__main__":
    main()
