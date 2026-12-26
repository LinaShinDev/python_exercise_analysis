import matplotlib.pyplot as plt
import numpy as np


def duration_basic_information(bike):
    print(bike.columns)
    print("head()--------------- ")
    print(bike.head())
    print("shape-----(numer of Rows, numer of Columns)---------- ")
    print(bike.shape)
    print("info--------------- ")
    # info don't need print()
    bike.info()
    print("describe--------------- ")
    # count : number of datas | mean : avg()|  min: min() |  25%: PERCENTILE_CONT(0.25) 제 1사분위수
    # 50%: PERCENTILE_CONT(0.5) 중앙값 | 75% : 제 3사분위수 PERCENTILE_CONT(0.75)
    # max: max() | std: STDDEV_SAMP() 표본 표준편차
    print(bike.describe())

    # mean is an average fo total datas
    # 50%(중앙값, median)is a data in center after sorting them in ASC
    # 최빈값(mode) : most frequent numer

    # 표준 편차: calculated based on mean (평균을 기준으로 계산)
    # checking if how the datas are spread based on mean (평균을 기준으로 데이터가 얼마나 퍼져있는지 계산하는 것)

    # IQR ( Interquartile Range) and MAD(Median Absolute Deviation):
    # checking how much the datas are spread based on 50%
    # IQR -> 75% - 25% 지점
    duration = bike["Total duration(min)"]
    # median을 중심으로 왼쪽이 q1, 오른쪽이 q3가 되며 중앙 두개의 평균이 q1, q3 가 됨
    q1 = duration.quantile(0.25)
    q3 = duration.quantile(0.75)
    print("IQR ---  ", q3 - q1)
    print("75% : ", q3, " | 25% :  ", q1)


    # MAD -> 중앙값으로부터 얼마나 멀리 떨어져있나 측정, 극단적인 값의 영향을 적게 받음
    # -> check how far each values are located and get the median of those values
    # [0,2,2,4,96] ->MAD is a median of absolute deviation
    # 이상치에 강건하다 -> robust to outliers이
    # MAD : 중앙값으로 부터 얼마나 멀리 떨어져있는지. 얘는 단위가 min인건가 duration이 분이라서?
    median = duration.median()
    print("Median ---  ", median)
    print((duration - median).abs())


def plot_duration_histogram(duration):
    q1 = duration.quantile(0.25)
    q3 = duration.quantile(0.75)

    iqr = q3 - q1
    # 이상치 outlier : 전체 데이터에서 유달리 높거나 낮은 관측치
    # iqr의 1.5배 만큼 양쪽으로 범위 확장하여 이상치 후보를 판단함
    # -> Rule of thumb 그냥 널리 사용하는 것
    # lower fence -> q1 - (iqr * 1.5) upper fence q3 + (iqr * 1.5)
    # Lower Fence (하한 경계) and Upper Fence (상한 경계) is to find the datas which are outlier candidates.
    # 이상치 후보에 들어가는 데이터는 고려되지 않는 듯.
    # <= 또는 >= 이 아니라 <와 > 임.
    # we should not remove outlier candidates from our datasets - because we don't know the purpose and reason.
    lower = q1 - iqr * 1.5
    upper = q3 + iqr * 1.5

    # plt.boxplot(duration, orientation="vertical")
    # plt.boxplot(duration, orientation="horizontal")
    # plot_duration_boxplot(df_bike["Total duration(min)"])
    # plt.show()

    # histogram 히스토그램
    # bin (구간) : Group by
    # bin width (구간의 너비) , 가로축 x axis , 세로축 y axis
    # frequency : count(*) -> 이때는 반개구간을 신경써야 함 (half-open interval)
    # Binning (구간화) : 연속 데이터를 일정 구간으로 나누는 작업
    # plt.hist(duration) # 히스토그램 그려주는 것, bar diagram /
    # bins=10 하면 구간경계값 10개 지정, range는 데이터 범위 지정 (where)
    # plt.show()

    plt.hist(duration, bins=20, range=(max(0, lower), upper))
    # modal bin (최빈 구간) : the tallest bar , we cannot know the exact mode(최빈값)
    # right-skewed distribution 우측 편향 분포 -> 오른쪽으로 가면 그래프 낮아지는


    plt.title("Histogram of London Bike Rental Duration")
    plt.xlabel("Duration (min)")
    plt.ylabel("Frequency")

    # Mean > median -> a few large values pull the mean upwards
    mean = np.mean(duration)
    plt.axvline(mean, color='red', linestyle='--', label='Mean (IQR data)')
    # draws vertical line
    median = np.median(duration)
    plt.axvline(median, color='green', linestyle=':', label='Median (IQR data)')
    plt.legend()

    plt.show()

    # numpy do a broadcasting

    data_deviation = duration - median
    #get absolute deviation
    absolute_deviation = np.abs(data_deviation)
    median_absolute_deviation = np.median(absolute_deviation) # 오름차순으로 자동 정리 해줌
    print("Median absolute deviation: ", median_absolute_deviation) # 6.79 minutes
    print(median) # 13.64 minutes
    # the typical distance(대표적인 거리) from the median is 6.79 minutes

