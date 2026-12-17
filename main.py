"""Write a three-word production outage alert to /output/entry.txt."""

from pathlib import Path

ENTRY = "Dashboards Threw Confetti (customers were the monitoring)"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.count("(") == 1 and ENTRY.endswith(")"), "one parenthetical"
    before_paren = ENTRY.split("(", 1)[0].strip()
    assert len(before_paren.split()) == 3, "exactly three words before '('"

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")

    read_back = output.read_text(encoding="utf-8")
    assert read_back == ENTRY
    assert 1 <= len(read_back) <= 140
    assert len(read_back.split("(", 1)[0].strip().split()) == 3
    assert "\n" not in read_back and "\r" not in read_back
    print(read_back)


if __name__ == "__main__":
    main()
