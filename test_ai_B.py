import pytest
from load_scores import load_scores


def test_spec_normal_data(tmp_path):
    p = tmp_path / "spec_normal.csv"
    p.write_text("이름,점수\n홍길동,90\n김철수,75\n", encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert len(kept) == 2
    assert len(skipped) == 0


def test_spec_skip_blank_lines(tmp_path):
    p = tmp_path / "spec_blank.csv"
    p.write_text("이름,점수\n\n홍길동,90\n\n", encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert len(kept) == 1


def test_spec_comma_in_quoted_name(tmp_path):
    p = tmp_path / "spec_comma.csv"
    p.write_text('이름,점수\n"박,지민",95\n', encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert kept == [("박,지민", 95)]


def test_spec_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_scores("unknown_file.csv")


def test_spec_header_only(tmp_path):
    p = tmp_path / "spec_empty.csv"
    p.write_text("이름,점수\n", encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert kept == []
    assert skipped == []


@pytest.mark.parametrize("score, is_valid", [
    (-1, False),
    (0, True),
    (100, True),
    (101, False),
])
def test_spec_boundary_values(tmp_path, score, is_valid):
    p = tmp_path / "spec_bound.csv"
    p.write_text(f"이름,점수\n테스터,{score}\n", encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert (len(kept) == 1) == is_valid


def test_spec_non_numeric_score_skipped(tmp_path):
    p = tmp_path / "spec_invalid.csv"
    p.write_text("이름,점수\n이영희,점수오류\n", encoding="utf-8")
    kept, skipped = load_scores(str(p))
    assert len(kept) == 0
    assert len(skipped) == 1