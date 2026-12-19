"""Write the lost-and-found notice entry to /output/entry.txt."""
import os

PARTS = [
    "FOUND: one wedding ring, engraved 'forever,",
    "terms and conditions apply.'",
    "Owner may claim it at the front desk,",
    "no questions asked, unlike at home.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    assert 1 <= len(ENTRY_TEXT) <= 160, "notice must fit the 160 character gate"
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
