import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

"""Day 1 복습 | 손계산은 주석에, SQL과 Python은 각 문제 아래에 작성하기."""


#Problem 1 영화관 대기 시간 분석
# %% 1. 영화관 대기 시간 (분) | 손계산
waiting_time = [3, 5, 7, 8, 10, 12, 15, 20, 100]

# Mean, Median =
#
# mean -> 180/9 = 20
# median -> 10

# Q1, Q3, IQR =
#
# q1 = (5+7)/2 = 6
# q3 area is on the right side of median
# so 12 15 20 100 is all in q3 area
# q3 = (15+20) / 2 = 17.5
# iqr = q3 - q1 = 17.5 - 6 = 11.5
#
# Lower fence, Upper fence =
#  lower fence 는 q1-(iqr*1.5) = 6-17.25 = -11.25
#  upper fence -> 17.5+17.25 = 34.75
# 이상치 후보 = 이상치 후보는 -11.25 이하는 없고 34.75 이상은 100 있다
# 절대편차를 오름차순으로 정렬하면 = 0 2 2 3 5 5 7 10 90
# MAD = 5

# 100분을 1,000분으로 바꾸면 어떤 통계량이 변하고 어떤 통계량이 유지될까?
# 100이 1000 분으로 바뀌면 mean will change but median won't change.
#
# 고객에게 예상 대기 시간을 안내한다면 평균과 중앙값 중 무엇을 선택할까? 왜?
# I would recommend using the median of 10 minutes because
# some customers might have arrived too early to have lunch or for other reasons.
# This might have increased the average waiting time.
# Although the average waiting time is 20 minutes,
# seven out of nine customers waited less than 20 minutes.
# Therefore, the mean may not accurately represent the typical customer experience.


# %% 2. 호텔 숙박 일수 (일) | SQL + Python
stay_days = [
    1, 2, 2, 3, 3, 3, 4, 4, 5, 5,
    5, 6, 7, 7, 8, 9, 10, 12, 14, 15,
    18, 20, 23, 35, 120,
]

# SQL | hotel_reservations 테이블의 stay_days를 0일부터 5일 간격으로 집계하기.
# bin_start, frequency 두 열을 출력하고 구간 시작값 기준 오름차순 정렬하기.
hotel_sql = """
select floor(stay_days/5) * 5 as bin_start, count(*) as frequency from hotel_reservations
group by bin_start order by bin_start asc
"""

# Python | 평균, 중앙값, IQR, MAD 계산하기.
# 전체 범위와 IQR 기반 이상치 경계 안의 범위로 히스토그램을 각각 그리기.
mean = np.mean(stay_days) # 13.64
median = np.median(stay_days) # 7
q1 = np.percentile(stay_days, 25) # 4.0
q3 = np.percentile(stay_days, 75) #14.0
iqr = q3 - q1
mad = np.median(np.abs(pd.Series(stay_days) - median)) #4
#np.array(stay_days) 도 가능
print(mad)

bin_width = 5
custom_bins = np.arange(0, max(stay_days)+bin_width+1, bin_width)
plt.hist(stay_days, bins=custom_bins)

# 평균과 중앙값을 수직선으로 표시하고 제목, 축 이름, 범례를 영어로 작성하기.
plt.axvline(x=mean, color="red", linestyle="--", label="Mean Length of Stay")
plt.axvline(x=median, color="green", linestyle=":", label="Median Length of Stay")
plt.title("Length of Stay - Graph 1")
plt.xlabel("Stay Days")
plt.ylabel("Frequency")
plt.legend()
plt.show()

# 두번째 그래프
stay_array = np.array(stay_days)
lower_fence = q1 - (iqr*1.5)# -11.0
upper_fence = q3 + (iqr*1.5) #29.0

filtered_array = stay_array[(upper_fence >= stay_array) & (stay_array >= max(0, lower_fence))]
filtered_mean = np.mean(filtered_array) #8.86
filtered_median = np.median(filtered_array) #6.0
print(filtered_mean, filtered_median)
iqr_bins = np.arange(max(0, lower_fence), upper_fence+bin_width+1, bin_width)
plt.hist(filtered_array, bins=iqr_bins)
plt.axvline(x=filtered_mean, color="red", linestyle="--", label="Mean Length of Stay")
plt.axvline(x=filtered_median, color="green", linestyle=":", label="Median Length of Stay")
plt.title("Length of Stay - Graph 2")
plt.xlabel("Stay Days")
plt.ylabel("Frequency")
plt.legend()
plt.show()
# 두 그래프에서 각각 어떤 특징이 잘 보일까? 분포는 어느 쪽으로 치우쳤을까?
#> The mean decreased considerably after filtering out the outlier candidates because some extreme values were outside the lower and upper fences.
#> As a result, the mean became closer to the median.

# 120일 기록은 어떻게 처리할까? 판단 근거는?
# Some people might stay longer than usual.
# As I've seen on social media, some people travel abroad to live in another country for a month.
# For a hotel, deleting these records could affect its business because they represent long-term guests.
# If we remove records of long-term stays, the model may struggle to predict future long-term stays accurately.
#> I would first check whether the actual check-in and check-out records exist to determine whether the data is valid or incorrect.
#
# SQL과 구간을 일치시키려면 bins를 어떻게 지정할까? 경계에 있는 값도 확인하기.
#SELECT reservation_id, check_in_date, check_out_date, stay_days, payment_amount
# FROM table_name
# WHERE check_out_date - check_in_date != stay_days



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
