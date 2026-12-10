
import pandas as pd

from src.validation.validator import validate_data


def test_validate_data():
    df = pd.DataFrame({
        "id": [1, 2, 3],
        "room_type": [
            "Private room",
            "Invalid room",
            "Entire home/apt"
        ],
        "neighbourhood_group": [
            "Manhattan",
            "Brooklyn",
            "Queens"
        ],
        "price": [100, 150, 0],
        "minimum_nights": [1, 2, 3],
        "number_of_reviews": [5, 10, 0],
        "latitude": [40.7, 40.8, 40.9],
        "longitude": [-73.9, -73.8, -73.7]
    })

    valid_df, rejected_df = validate_data(df)

    assert len(valid_df) == 1
    assert len(rejected_df) == 2
    assert valid_df.iloc[0]["id"] == 1
