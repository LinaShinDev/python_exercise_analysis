from data_loader import load_bike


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
    # 50%(중앙값)is a data in center after sorting them in ASC
    # 최빈값(mode) : most frequent numer

    #표준 편차: calculated based on mean (평균을 기준으로 계산)
    # checking if how the datas are spread based on mean (평균을 기준으로 데이터가 얼마나 퍼져있는지 계산하는 것)
    #IQR ( Interquartile Range) and MAD(Median Absolute Deviation):
    # checking how much the datas are spread based on 50%
    # IQR -> 75% - 25% 지점
    # MAD -> 중앙값으로부터 얼마나 멀리 떨어져있나 측정, 극단적인 값의 영향을 적게 받음
    print("IQR : ")
    # print(df_bike.quantile(0.75))
    # print(df_bike.quantile(0.25))

if __name__ == "__main__":
    main()
