import matplotlib.pyplot as plt


def plot_duration_histogram(duration, q1, q3):
    iqr = q3 - q1
    lower = q1 - iqr * 1.5
    upper = q3 + iqr * 1.5

    plt.hist(duration, bins=20, range=(max(0, lower), upper))
    plt.title("Histogram of London Bike Rental Duration")
    plt.xlabel("Duration (min)")
    plt.ylabel("Frequency")
    plt.show()
    # model bin (최빈 구간) : the tallest bar , we cannot know the exact mode(최빈값)
    # right-skewed distribution 우측 편향 분포 -> 오른쪽으로 가면 그래프 낮아지는