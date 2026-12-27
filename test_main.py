import os

from main import ENTRY, main


def test_entry_length():
    assert 1 <= len(ENTRY) <= 160
    assert 90 <= len(ENTRY) <= 130


def test_one_sentence_ish():
    assert ENTRY.endswith(".")
    # No internal sentence terminators.
    assert ENTRY.count(".") == 1
    assert "!" not in ENTRY
    assert "?" not in ENTRY


def test_writes_file():
    main()
    candidates = ["/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")]
    written = [p for p in candidates if os.path.exists(p)]
    assert written, "entry.txt was not written"
    with open(written[0], encoding="utf-8") as f:
        assert f.read() == ENTRY
