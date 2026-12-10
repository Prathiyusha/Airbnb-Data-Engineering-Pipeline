import pandas as pd


FILE_PATH = "data/raw/AB_NYC_2019.csv"


def profile_dataset(file_path):
    df = pd.read_csv(file_path)

    print("\n===== DATASET OVERVIEW =====")
    print(f"Number of rows    : {df.shape[0]}")
    print(f"Number of columns : {df.shape[1]}")

    print("\n===== COLUMN NAMES =====")
    print(df.columns.tolist())

    print("\n===== DATA TYPES =====")
    print(df.dtypes)

    print("\n===== MISSING VALUES =====")
    print(df.isnull().sum())

    print("\n===== DUPLICATE ROWS =====")
    print(df.duplicated().sum())

    print("\n===== SAMPLE DATA =====")
    print(df.head())

    print("\n===== NUMERICAL SUMMARY =====")
    print(df.describe())


if __name__ == "__main__":
    profile_dataset(FILE_PATH)