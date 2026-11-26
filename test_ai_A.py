import pytest
from load_scores import load_scores


def test_normal_scores_file():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 5
    assert kept[0] == ("김하나", 88)
    assert ("최,네번", 77) in kept


def test_weird_scores_file():
    kept, skipped = load_scores("weird.csv")
    assert isinstance(kept, list)
    assert len(skipped) > 0


def test_empty_header_only_file():
    kept, skipped = load_scores("empty.csv")
    assert kept == []
    assert skipped == []


def test_nonexistent_file_raises():
    with pytest.raises(FileNotFoundError):
        load_scores("does_not_exist.csv")


def test_malformed_and_blank_rows(tmp_path):
    p = tmp_path / "malformed.csv"
    p.write_text(
        "이름,점수\n"
        "\n"
        "정상학생,85\n"
        "점수없음\n"
        "문자점수,abc\n",
        encoding="utf-8",
    )
    kept, skipped = load_scores(str(p))
    assert kept == [("정상학생", 85)]
    assert len(skipped) == 2


@pytest.mark.parametrize("score, expected_kept", [
    (-1, 0),
    (0, 1),
    (100, 1),
    (101, 0),
])
def test_score_range_boundaries(tmp_path, score, expected_kept):
    p = tmp_path / "range.csv"
    p.write_text(f"이름,점수\n학생,{score}\n", encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert len(kept) == expected_kept