from pathlib import Path

import pandas as pd

data_dir = Path(__file__).resolve().parent / "data"


def load_bike() -> pd.DataFrame:
    bike_files = [
        "441JourneyDataExtract01Apr2026-15Apr2026.csv",
        "442JourneyDataExtract16Apr2026-30Apr2026.csv",
        "443JourneyDataExtract01May2026-16May2026.csv",
        "444JourneyDataExtract17May2026-31May2026.csv",
    ]

    # some columns requires string format
    id_columns = ["Number", "Start station number", "End station number", "Bike number"]
    df_bike = pd.concat(
        (pd.read_csv(data_dir / name, dtype={col: "string" for col in id_columns},
                     parse_dates=["Start date", "End date"]) for name in bike_files),
        ignore_index=True,
    )

    # changed millisecond to minute
    df_bike["Total duration(min)"] = df_bike["Total duration (ms)"].div(60000).round(2)
    return df_bike
