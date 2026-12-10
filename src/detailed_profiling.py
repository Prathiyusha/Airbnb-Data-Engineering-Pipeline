
import pandas as pd

FILE_PATH = "data/raw/AB_NYC_2019.csv"


def detailed_profile(file_path):

    df = pd.read_csv(file_path)

    print("\n===== UNIQUE ROOM TYPES =====")
    print(df["room_type"].value_counts())

    print("\n===== NEIGHBOURHOOD GROUPS =====")
    print(df["neighbourhood_group"].value_counts())

    print("\n===== PRICE ANALYSIS =====")
    print(df["price"].describe())

    print("\n===== ZERO OR NEGATIVE PRICES =====")
    print(df[df["price"] <= 0].shape[0])

    print("\n===== MINIMUM NIGHTS ANALYSIS =====")
    print(df["minimum_nights"].describe())

    print("\n===== INVALID MINIMUM NIGHTS =====")
    print(df[df["minimum_nights"] <= 0].shape[0])

    print("\n===== AVAILABILITY ANALYSIS =====")
    print(df["availability_365"].describe())

    print("\n===== NEGATIVE REVIEWS PER MONTH =====")
    print(df[df["reviews_per_month"] < 0].shape[0])

    print("\n===== MISSING REVIEW DATE ANALYSIS =====")
    print(
        df.groupby(df["last_review"].isnull())[
            "number_of_reviews"
        ].describe()
    )

    print("\n===== ZERO REVIEW COUNT =====")
    print((df["number_of_reviews"] == 0).sum())


if __name__ == "__main__":
    detailed_profile(FILE_PATH)
