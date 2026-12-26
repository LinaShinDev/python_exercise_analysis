"""Day 1 복습 | 손계산은 주석에, SQL과 Python은 각 문제 아래에 작성하기."""


#Problem 1 영화관 대기 시간 분석
# %% 1. 영화관 대기 시간 (분) | 손계산
waiting_time = [3, 5, 7, 8, 10, 12, 15, 20, 100]

# Mean, Median =
# Q1, Q3, IQR =                         (NumPy 기본 백분위수 기준)
# Lower fence, Upper fence =
# 이상치 후보 =
# 절대편차를 오름차순으로 정렬하면 =
# MAD =

# 100분을 1,000분으로 바꾸면 어떤 통계량이 변하고 어떤 통계량이 유지될까?
# 고객에게 예상 대기 시간을 안내한다면 평균과 중앙값 중 무엇을 선택할까? 왜?


# %% 2. 호텔 숙박 일수 (일) | SQL + Python
stay_days = [
    1, 2, 2, 3, 3, 3, 4, 4, 5, 5,
    5, 6, 7, 7, 8, 9, 10, 12, 14, 15,
    18, 20, 23, 35, 120,
]

# SQL | hotel_reservations 테이블의 stay_days를 0일부터 5일 간격으로 집계하기.
# bin_start, frequency 두 열을 출력하고 구간 시작값 기준 오름차순 정렬하기.
hotel_sql = """

"""

# Python | 평균, 중앙값, IQR, MAD 계산하기.
# 전체 범위와 IQR 기반 이상치 경계 안의 범위로 히스토그램을 각각 그리기.
# 평균과 중앙값을 수직선으로 표시하고 제목, 축 이름, 범례를 영어로 작성하기.

# 두 그래프에서 각각 어떤 특징이 잘 보일까? 분포는 어느 쪽으로 치우쳤을까?
# 120일 기록은 어떻게 처리할까? 판단 근거는?
# SQL과 구간을 일치시키려면 bins를 어떻게 지정할까? 경계에 있는 값도 확인하기.


# %% 3. 카페 서비스 시간 (분) | 함수 구현 + 결과 해석
cafe_a = [4, 5, 5, 6, 6, 6, 7, 7, 8, 8, 9]
cafe_b = [1, 2, 3, 3, 4, 6, 8, 9, 10, 12, 30]


def calculate_statistics():
    """평균, 중앙값, 모표준편차, Q1, Q3, IQR, MAD를 계산해 반환하기."""
    pass

# 두 카페에 같은 함수를 적용하고 결과를 비교하기.
# 통계량          | Cafe A | Cafe B
# Mean            |        |
# Median          |        |
# Population SD   |        |
# Q1              |        |
# Q3              |        |
# IQR             |        |
# MAD             |        |

# 어느 카페가 일반적으로 더 빠를까? 어느 쪽의 서비스 시간이 더 일정할까?
# 중앙값만으로 비교할 수 있을까? 매니저라면 어떤 지표를 KPI로 선택할까?

# English challenge | 3~4문장으로 답하기.
# Which café provides more consistent service, and what statistical evidence
# supports your conclusion?
