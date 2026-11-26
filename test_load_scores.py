import pytest
from load_scores import load_scores


# 정상 ①: 평범한 파일 읽기
def test_정상_파일을_읽는다():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 5


# 정상 ②: 빈 줄이 섞였을 때 건너뛰기
def test_빈_줄은_건너뛴다(tmp_path):
    csv_file = tmp_path / "blank.csv"
    csv_file.write_text("이름,점수\n김하나,88\n\n이둘,92\n", encoding="utf-8")
    kept, skipped = load_scores(str(csv_file))
    assert len(kept) == 2


# 정상 ③: 이름에 쉼표가 있을 때
def test_이름에_쉼표가_있어도_읽는다():
    kept, skipped = load_scores("scores.csv")
    names = [name for name, score in kept]
    assert "최,네번" in names


# 예외 ①: 없는 파일을 주면 FileNotFoundError 발생
def test_없는_파일이면_오류가_난다():
    with pytest.raises(FileNotFoundError):
        load_scores("없는파일.csv")


# 예외 ②: 헤더만 있으면 빈 결과 반환
def test_헤더만_있으면_빈_결과():
    kept, skipped = load_scores("empty.csv")
    assert kept == []
    assert skipped == []


# 경계 ①~③: 0점, 100점, 101점 등 경계값 한 번에 검사
@pytest.mark.parametrize("점수, 유효한가", [
    (-1, False),   # 경계 바로 아래
    (0, True),     # 아래쪽 경계
    (1, True),
    (99, True),
    (100, True),   # 위쪽 경계
    (101, False),  # 경계 바로 위
])
def test_점수_경계값(tmp_path, 점수, 유효한가):
    csv_file = tmp_path / "boundary.csv"
    csv_file.write_text(f"이름,점수\n테스트,{점수}\n", encoding="utf-8")
    kept, skipped = load_scores(str(csv_file))
    assert (len(kept) == 1) == 유효한가
    # 커버리지 보완: 55-56번 줄(이름이 비어 있는 경우) 검증
def test_이름이_비어있으면_건너뛴다(tmp_path):
    csv_file = tmp_path / "no_name.csv"
    csv_file.write_text("이름,점수\n,85\n", encoding="utf-8")
    kept, skipped = load_scores(str(csv_file))
    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][2] == "이름이 비어 있음"