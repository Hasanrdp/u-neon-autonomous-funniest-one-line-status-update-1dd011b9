"""Write the one-line status update to /output/entry.txt."""

import hashlib
import os

EXPECTED_BYTES = 112
EXPECTED_SHA256 = "4704f2246c6ab3e857f67b2582f9f91bc79d156463dab776d39e1a9ecce07ffb"

LINE = (
    "Day 3 update: I no longer work on the five-minute task; "
    "I just provide companionship so it doesn't feel rushed."
)


def main() -> None:
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
