from data_loader import load_bike
from visualization import plot_duration_histogram

import matplotlib.pyplot as plt


def main():
    df_bike = load_bike()
    print(df_bike.columns)
    print("head()--------------- ")
    print(df_bike.head())
    print("shape-----(numer of Rows, numer of Columns)---------- ")
    print(df_bike.shape)
    print("info--------------- ")
    # info don't need print()
    df_bike.info()
    print("describe--------------- ")
    # count : number of datas | mean : avg()|  min: min() |  25%: PERCENTILE_CONT(0.25) 제 1사분위수
    # 50%: PERCENTILE_CONT(0.5) 중앙값 | 75% : 제 3사분위수 PERCENTILE_CONT(0.75)
    # max: max() | std: STDDEV_SAMP() 표본 표준편차
    print(df_bike.describe())

    # mean is an average fo total datas
    # 50%(중앙값, median)is a data in center after sorting them in ASC
    # 최빈값(mode) : most frequent numer

    #표준 편차: calculated based on mean (평균을 기준으로 계산)
    # checking if how the datas are spread based on mean (평균을 기준으로 데이터가 얼마나 퍼져있는지 계산하는 것)


    #IQR ( Interquartile Range) and MAD(Median Absolute Deviation):
    # checking how much the datas are spread based on 50%
    # IQR -> 75% - 25% 지점
    # MAD -> 중앙값으로부터 얼마나 멀리 떨어져있나 측정, 극단적인 값의 영향을 적게 받음
    # -> check how far each values are located and get the median of those values
    # [0,2,2,4,96] ->MAD is a median of absolute deviation
    # 이상치에 강건하다 -> robust to outliers이
    duration = df_bike["Total duration(min)"]
    print("IQR ---  ", duration.quantile(0.75) - duration.quantile(0.25))
    print("75% : ", duration.quantile(0.75)," | 25% :  ", duration.quantile(0.25))

    q1 = duration.quantile(0.25)
    q3 = duration.quantile(0.75)
    #plt.boxplot(duration, orientation="vertical")
    #plt.boxplot(duration, orientation="horizontal")
    # plot_duration_boxplot(df_bike["Total duration(min)"])
    #plt.show()

    #MAD : 중앙값으로 부터 얼마나 멀리 떨어져있는지. 얘는 단위가 min인건가 duration이 분이라서?
    median = duration.median()
    print("Median ---  ", median)
    print((duration-median).abs())



    #이상치 outlier : 전체 데이터에서 유달리 높거나 낮은 관측치
    # iqr의 1.5배 만큼 양쪽으로 범위 확장하여 이상치 후보를 판단함
    # -> Rule of thumb 그냥 널리 사용하는 것
    # Lower Fence (하한 경계) and Upper Fence (상한 경계) is to find the datas which are outlier candidates.
    # 이상치 후보에 들어가는 데이터는 고려되지 않는 듯.
    # <= 또는 >= 이 아니라 <와 > 임.
    # we should not remove outlier candidates from our datasets - because we don't know the purpose and reason.


    #histogram 히스토그램
    # bin (구간) : Group by
    # bin width (구간의 너비) , 가로축 x axis , 세로축 y axis
    # frequency : count(*) -> 이때는 반개구간을 신경써야 함 (half-open interval)
    # Binning (구간화) : 연속 데이터를 일정 구간으로 나누는 작업
    #plt.hist(duration) # 히스토그램 그려주는 것, bar diagram /
    # bins=10 하면 구간경계값 10개 지정, range는 데이터 범위 지정 (where)
    #plt.show()
    plot_duration_histogram(duration, q1, q3)


    # Mean > median -> a few large values pull the mean upwards


if __name__ == "__main__":
    main()
