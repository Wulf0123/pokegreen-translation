import argparse
import hashlib
import json
from pathlib import Path


BASE_SHA1 = {
    "1.0": "82c0eef40a5e2423699d9fd8ba15dfaa8b51d196",
    "1.1": "4b97cd44aa3f0dd290bfe7b3ac17b7bd8270897b",
}
ROM_SIZE = 512 * 1024
BANK_SIZE = 16 * 1024
CHECKSUM_OFFSET = 0x14E


def build(original, manifest):
    base_hash = hashlib.sha1(original).hexdigest()
    if manifest.get("format") == "green-parity-bundle-1":
        revision = next((version for version, digest in BASE_SHA1.items() if digest == base_hash), None)
        if revision is None:
            raise ValueError("Use a clean Japanese Green 1.0 or 1.1 ROM")
        manifest = manifest["revisions"][revision]
    if manifest.get("format") != "green-strict-1":
        raise ValueError("Unrecognized Green Parity manifest")
    revision = manifest["revision"]
    if len(original) != ROM_SIZE or base_hash != BASE_SHA1.get(revision):
        raise ValueError(f"Use the clean Japanese Green {revision} ROM for this manifest")

    output = bytearray(original)
    written = {}
    for region in manifest["regions"]:
        start = region["offset"]
        capacity = region["capacity"]
        replacement = bytes.fromhex(region["bytes"])
        end = start + capacity
        if not (0 <= start < end <= ROM_SIZE and 0 < len(replacement) <= capacity):
            raise ValueError(f"Invalid bounds for {region['label']}")
        if start // BANK_SIZE != (end - 1) // BANK_SIZE or start < 0x150:
            raise ValueError(f"Invalid ROM allocation for {region['label']}")
        for offset, value in enumerate(replacement, start):
            if written.setdefault(offset, value) != value:
                raise ValueError(f"Conflicting bytes at {offset:#x}")
            output[offset] = value

    output[CHECKSUM_OFFSET:CHECKSUM_OFFSET + 2] = b"\0\0"
    checksum = sum(output) & 0xFFFF
    output[CHECKSUM_OFFSET:CHECKSUM_OFFSET + 2] = checksum.to_bytes(2, "big")
    if hashlib.sha1(output).hexdigest() != manifest["target_sha1"]:
        raise ValueError("Build differs from the verified Parity ROM")
    return bytes(output)


def main():
    parser = argparse.ArgumentParser(description="Build a Green Parity ROM from its verified byte manifest")
    parser.add_argument("original", type=Path)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        image = build(args.original.read_bytes(), json.loads(args.manifest.read_text(encoding="utf-8")))
        with args.output.open("xb") as target:
            target.write(image)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"{exc}\n")
    print(args.output)


if __name__ == "__main__":
    main()
