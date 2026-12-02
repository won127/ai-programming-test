from pathlib import Path
import pandas as pd


def 정제(df):
    # 원본 데이터를 보호하기 위해 복사본을 만든다.
    cleaned = df.copy()

    # 1) 점수가 비어 있는 행을 삭제한다.
    cleaned = cleaned.dropna(subset=["점수"])
    print("1단계(빈 점수 삭제) 후 남은 행 수:", len(cleaned))

    # 2) 모든 열이 완전히 같은 중복 행은 하나만 남기고 삭제한다.
    cleaned = cleaned.drop_duplicates()
    print("2단계(중복 행 삭제) 후 남은 행 수:", len(cleaned))

    # 3) 반과 과목 열의 앞뒤 공백을 제거한다.
    cleaned["반"] = cleaned["반"].str.strip()
    cleaned["과목"] = cleaned["과목"].str.strip()
    print("3단계(앞뒤 공백 제거) 후 남은 행 수:", len(cleaned))

    # 4) 점수가 0 이상 100 이하가 아닌 행을 삭제한다.
    cleaned = cleaned[(cleaned["점수"] >= 0) & (cleaned["점수"] <= 100)]
    print("4단계(이상한 점수 삭제) 후 남은 행 수:", len(cleaned))

    # 정제가 끝난 데이터프레임을 반환한다.
    return cleaned


# --- 실행 ---
csv_path = Path(__file__).resolve().parent / "scores_2026.csv"
df = pd.read_csv(csv_path)
print("원본 행 수:", len(df))

result = 정제(df)
print(result.head())

# --- 정제 결과 고유값 확인 ---
print(sorted(result["반"].unique()))
print(sorted(result["과목"].unique()))

math_df = result[result["과목"] == "수학"]; print("수학 행 수:", len(math_df))

# '반'으로 묶어 점수 평균 내기
반별_평균 = result.groupby("반")["점수"].mean()
print("[반별 점수 평균]")
print(반별_평균)

# '과목'과 '반' 두 기준으로 묶어 점수 평균 내기
과목_반별_평균 = result.groupby(["과목", "반"])["점수"].mean()
print("\n[과목·반별 점수 평균]")
print(과목_반별_평균)

def 반별평균(df):
    # '반'으로 묶어 개수·평균·중앙값·최댓값 표를 만들고 소수 둘째 자리까지 반올림한다.
    통계표 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print("\n[반별 요약 통계]")
    print(통계표)

    # 반 이름을 인덱스로 하는 평균값 Series를 반환한다.
    return 통계표["mean"]


# --- 실행 ---
반별_평균_결과 = 반별평균(result)
print("\n[반별평균(result) 반환값]")
print(반별_평균_결과)


