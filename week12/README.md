# AI-programmin## 데이터
- **파일:** `scores_2026.csv` (수업 배포 데이터, 원본 114행 5열 → 정제 후 100행 5열)
- **열 설명:** 학번(학생 번호), 이름(학생명), 반(소속 반), 과목(응시 과목), 점수(0~100 범위의 시험 성적)
- **빈칸 처리 방법과 이유:** 점수가 비어 있는 6개 행은 0점이나 평균값으로 채우지 않고 **삭제**했다. 임의의 값으로 채울 경우 반별·과목별 평균 통계가 왜곡될 수 있기 때문이다.
```[cite: 7, 15, 30]

---

### 4. GitHub 커밋 & 푸시 (나눠서 하기)
터미널에서 먼저 `AI-programming` 최상위 폴더로 한 칸 올라간 뒤(`cd ..`), **기능(`feat`)과 테스트(`test`)를 나눠서** 커밋·푸시합니다. 아래 명령어를 차례대로 입력하세요.

```powershell
cd ..
git add week12/analysis.py
git commit -m "feat: 성적 CSV 정제와 반별 통계 분석 추가"
git push

git add week12/test_analysis.py
git commit -m "test: 행수 합계 손계산 검증 네 케이스 추가"
git push

git add week12/README.md
git commit -m "docs: week12 데이터 설명 및 빈칸 처리 이유 추가"
git push
```[cite: 30]

---

