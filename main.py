from data_loader import load_bike
from visualization import plot_duration_histogram,duration_basic_information
from exercises.day01 import calculate_statistics

import matplotlib.pyplot as plt


def main():
    df_bike = load_bike()

    # duration_basic_information(df_bike)
    #
    # duration = df_bike["Total duration(min)"]
    # plot_duration_histogram(duration)

    #first exercise
    calculate_statistics()

if __name__ == "__main__":
    main()
