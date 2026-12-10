
import pandas as pd

from src.transformation.transformer import transform_data


def test_transform_data():
    df = pd.DataFrame({
        "price": [80, 150, 300],
        "minimum_nights": [3, 15, 45],
        "calculated_host_listings_count": [1, 5, 2],
        "number_of_reviews": [0, 10, 25]
    })

    result = transform_data(df)

    assert result["price_category"].astype(str).tolist() == [
        "Budget", "Moderate", "Premium"
    ]

    assert result["stay_type"].tolist() == [
        "Short Stay", "Medium Stay", "Long Stay"
    ]

    assert result["host_type"].tolist() == [
        "Single Listing",
        "Multiple Listings",
        "Multiple Listings"
    ]

    assert result["has_reviews"].tolist() == [
        False, True, True
    ]
