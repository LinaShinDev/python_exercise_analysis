import matplotlib.pyplot as plt
import numpy as np


def plot_duration_histogram(duration, q1, q3):
    iqr = q3 - q1
    lower = q1 - iqr * 1.5
    upper = q3 + iqr * 1.5

    plt.hist(duration, bins=20, range=(max(0, lower), upper))
    # modal bin (최빈 구간) : the tallest bar , we cannot know the exact mode(최빈값)
    # right-skewed distribution 우측 편향 분포 -> 오른쪽으로 가면 그래프 낮아지는


    plt.title("Histogram of London Bike Rental Duration")
    plt.xlabel("Duration (min)")
    plt.ylabel("Frequency")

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

