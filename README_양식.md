# 성적 CSV 읽기 및 검증

## ① 무엇을 하나요 (What)

[load_scores.py](./load_scores.py)의 `load_scores(path)` 함수는 성적 CSV 파일을 읽어 유효한 이름·점수 목록과 건너뛴 행의 기록을 돌려줍니다. 유효한 점수는 0~100의 정수이며, 잘못된 행은 줄 번호·원본 내용·사유와 함께 기록합니다.

## ② 왜 만들었나요 (Why)

실제 성적 데이터를 다루다 보면 빈 줄, 이름 내부의 쉼표, 숫자가 아닌 값이나 0~100점 범위를 벗어난 오입력 데이터가 자주 섞여 들어옵니다. 이런 예외 상황을 사전에 걸러내지 않으면 프로그램이 비정상 종료되거나 잘못된 성적 통계가 산출되기 때문에, 데이터 검증과 오류 기록을 자동화하기 위해 만들었습니다.

## ③ 어떻게 쓰나요 (How)

프로그램 실행에는 Python 표준 라이브러리만 사용합니다. 테스트와 커버리지 측정에는 `pytest`와 `pytest-cov`가 필요합니다.

```bash
# 테스트 도구 설치
python -m pip install pytest pytest-cov

# scores.csv 읽기
python load_scores.py scores.csv
```

실행하면 유효한 점수와 건너뛴 행의 수 및 내용을 출력합니다. 입력 파일 경로를 생략하면 기본값으로 `scores.csv`를 사용합니다.

## ④ 어떻게 테스트하나요

직접 작성한 테스트를 실행하고 커버리지도 확인하려면 다음 명령을 사용합니다.

```bash
python -m pytest --cov=load_scores --cov-report=term-missing test_load_scores.py
```

확인한 결과:

```text
test_load_scores.py ............                                         [100%]
12 passed

Name             Stmts   Miss  Cover   Missing
----------------------------------------------
load_scores.py      45      9    80%   77-86
----------------------------------------------
TOTAL               45      9    80%
```

미실행으로 표시된 77~86행은 명령행 실행 부분입니다. 테스트는 함수를 직접 불러 검사합니다.

## ⑤ 파일 구성

| 파일 | 하는 일 |
| --- | --- |
| [load_scores.py](./load_scores.py) | CSV를 읽고 유효한 점수와 건너뛴 행을 분리합니다. |
| [test_load_scores.py](./test_load_scores.py) | 직접 작성한 `load_scores` 단위 테스트입니다. |
| [test_ai_A.py](./test_ai_A.py) | 코드 입력 방식으로 만든 AI 테스트 비교용 파일입니다. |
| [test_ai_B.py](./test_ai_B.py) | 명세 입력 방식으로 만든 AI 테스트 비교용 파일입니다. |
| [prompts.txt](./prompts.txt) | 11주차 테스트 생성 실습에 사용할 프롬프트입니다. |
| [scores.csv](./scores.csv) | 정상·오류 사례가 섞인 예시 성적 파일입니다. |
| [empty.csv](./empty.csv) | 헤더만 있는 CSV 예시입니다. |
| [weird.csv](./weird.csv) | 형식이 잘못되거나 범위를 벗어난 값의 CSV 예시입니다. |
| [bug3_logic.py](./bug3_logic.py) | 최대 점수와 합격자 수를 구하는 논리 오류 실습 코드입니다. |

## ⑥ 만든 사람 · AI를 어디에 썼는지

- 만든 사람: 안요한 · 2026100460
- AI를 쓴 곳: AI 비교 실험용 테스트(`test_ai_A.py`, `test_ai_B.py`) 생성 및 `README.md` 초안 작성에 활용했습니다.
- 내가 직접 판단한 것: 명세서 6칸 기준 단위 테스트(`test_load_scores.py`)를 직접 설계·작성했으며, 커버리지 미실행 줄(`77-86`행) 원인과 `bug3_logic.py`의 버그 고착 여부(`== 85` vs `== 95`)를 직접 검증했습니다.

## 라이선스

이 프로젝트는 학습 및 실습 목적으로 작성되었으며 MIT License를 따릅니다.