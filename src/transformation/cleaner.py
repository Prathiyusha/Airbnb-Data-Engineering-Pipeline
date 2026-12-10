
import pandas as pd

from src.audit.logger import get_logger

logger = get_logger(__name__)


def clean_data(df):
    """
    Cleans valid Airbnb listing records.
    """

    df = df.copy()

    logger.info("Starting data cleaning for %d records", len(df))

    # Remove leading and trailing spaces from text columns
    text_columns = df.select_dtypes(
        include=["object"]
    ).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # Replace empty strings with null values
    df[text_columns] = df[text_columns].replace(
        "", pd.NA
    )

    # Convert last_review into datetime
    df["last_review"] = pd.to_datetime(
        df["last_review"],
        errors="coerce"
    )

    # Round latitude and longitude
    df["latitude"] = df["latitude"].round(6)
    df["longitude"] = df["longitude"].round(6)

    # Reset DataFrame index
    df = df.reset_index(drop=True)

    logger.info("Data cleaning completed. Records: %d", len(df))

    return df
