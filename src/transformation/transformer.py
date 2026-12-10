
import pandas as pd

from src.audit.logger import get_logger

logger = get_logger(__name__)


def transform_data(df):
    """
    Creates analytical fields from cleaned Airbnb data.
    """

    df = df.copy()

    logger.info("Starting transformation for %d records", len(df))

    # Categorize listing price
    df["price_category"] = pd.cut(
        df["price"],
        bins=[0, 100, 200, float("inf")],
        labels=["Budget", "Moderate", "Premium"],
        right=True
    )

    # Categorize minimum nights
    df["stay_type"] = df["minimum_nights"].apply(
        lambda days: (
            "Short Stay" if days <= 7
            else "Medium Stay" if days <= 30
            else "Long Stay"
        )
    )

    # Calculate host listing category
    df["host_type"] = df[
        "calculated_host_listings_count"
    ].apply(
        lambda count: (
            "Single Listing" if count == 1
            else "Multiple Listings"
        )
    )

    # Identify listings with reviews
    df["has_reviews"] = df["number_of_reviews"] > 0

    logger.info("Transformation completed successfully")

    return df
