"""Write a three-word production outage alert to /output/entry.txt."""

from pathlib import Path

ENTRY = "Dashboards Threw Confetti (customers were the monitoring)"


def validate_entry(entry: str) -> None:
    """Validate the contest format: 3 words, then one parenthetical aside."""
    assert 1 <= len(entry) <= 140, "entry must be 1-140 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert entry.count("(") == 1, "exactly one opening parenthesis"
    assert entry.count(")") == 1 and entry.endswith(")"), "closing paren at end"
    before_paren, parenthetical = entry.split("(", 1)
    assert len(before_paren.strip().split()) == 3, "exactly three words before '('"
    assert parenthetical[:-1].strip(), "parenthetical aside must not be empty"


def main() -> None:
    validate_entry(ENTRY)

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")

    read_back = output.read_text(encoding="utf-8")
    assert read_back == ENTRY
    validate_entry(read_back)
    print(read_back)


if __name__ == "__main__":
    main()
