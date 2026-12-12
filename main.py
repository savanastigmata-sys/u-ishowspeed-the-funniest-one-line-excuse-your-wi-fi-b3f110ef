import os

LINE = (
    "I didn't drop you \u2014 47 devices begged for DHCP leases, "
    "the smart fridge took the last one, so I blinked red and "
    "rebooted just to feel something."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
