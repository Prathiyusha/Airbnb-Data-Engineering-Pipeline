
import pandas as pd

from src.transformation.cleaner import clean_data


def test_clean_data():
    df = pd.DataFrame({
        "id": [1],
        "name": ["  Test Listing  "],
        "last_review": ["2019-01-15"],
        "latitude": [40.712345678],
        "longitude": [-73.987654321]
    })

    cleaned_df = clean_data(df)

    assert cleaned_df.iloc[0]["name"] == "Test Listing"
    assert pd.api.types.is_datetime64_any_dtype(
        cleaned_df["last_review"]
    )
    assert cleaned_df.iloc[0]["latitude"] == 40.712346
    assert cleaned_df.index.tolist() == [0]
