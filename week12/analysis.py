import pandas as pd

def 정제(df):
    print("시작        ", len(df))
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거  ", len(df))
    df = df.drop_duplicates()
    print("중복 제거   ", len(df))
    #df["반"]   = df["반"].str.strip()
    #df["과목"] = df["과목"].str.strip()
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거", len(df))
    return df

def 반별평균(df):
    return df.groupby("반")["점수"].mean()

if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv")
    clean_df = 정제(df)

    # ① 필터링 (B 프롬프트)
    math_df = clean_df[clean_df["과목"] == "수학"]
    print("\n[1] 수학 과목 행 수:", len(math_df))

    # ② 그룹화 (C 프롬프트)
    print("\n[2-1] 반별 평균:")
    print(반별평균(clean_df))

    print("\n[2-2] 과목 × 반별 평균:")
    print(clean_df.groupby(["과목", "반"])["점수"].mean())

    # ③ 통계 (D 프롬프트)
    print("\n[3] 반별 통계 (개수, 평균, 중앙값, 최댓값):")
    stats = clean_df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(stats)