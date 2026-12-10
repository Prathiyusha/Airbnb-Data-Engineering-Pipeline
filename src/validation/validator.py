
import pandas as pd

from src.audit.logger import get_logger

logger = get_logger(__name__)

VALID_ROOM_TYPES = [
    "Entire home/apt",
    "Private room",
    "Shared room"
]

VALID_NEIGHBOURHOOD_GROUPS = [
    "Manhattan",
    "Brooklyn",
    "Queens",
    "Bronx",
    "Staten Island"
]


def validate_data(df):
    df = df.copy()

    logger.info("Starting validation for %d records", len(df))

    # Identify invalid records
    rules = {
        "missing_id": df["id"].isnull(),
        "duplicate_id": df["id"].duplicated(keep="first"),
        "missing_room_type": df["room_type"].isnull(),
        "invalid_room_type": ~df["room_type"].isin(VALID_ROOM_TYPES),
        "invalid_neighbourhood": ~df["neighbourhood_group"].isin(
            VALID_NEIGHBOURHOOD_GROUPS
        ),
        "invalid_price": df["price"] <= 0,
        "invalid_minimum_nights": df["minimum_nights"] < 1,
        "invalid_reviews": df["number_of_reviews"] < 0,
        "invalid_latitude": ~df["latitude"].between(-90, 90),
        "invalid_longitude": ~df["longitude"].between(-180, 180)
    }

    # Combine all validation failures
    invalid_mask = pd.Series(False, index=df.index)

    for condition in rules.values():
        invalid_mask |= condition

    # Capture all rejection reasons for each record
    df["rejection_reason"] = ""

    for reason, condition in rules.items():
        df.loc[condition, "rejection_reason"] += reason + ";"

    valid_df = df[~invalid_mask].drop(
        columns=["rejection_reason"]
    ).copy()

    rejected_df = df[invalid_mask].copy()

    logger.info("Valid records: %d", len(valid_df))
    logger.warning("Rejected records: %d", len(rejected_df))

    return valid_df, rejected_df
