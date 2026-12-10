
import pandas as pd

from src.loading.database import get_db_connection
from src.loading.loader import load_data


def test_load_data():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM airbnb_listings_test")
    connection.commit()

    cursor.close()
    connection.close()

    test_df = pd.DataFrame({
        "id": [999999],
        "name": ["Test Listing"],
        "host_id": [12345],
        "host_name": ["Test Host"],
        "neighbourhood_group": ["Manhattan"],
        "neighbourhood": ["Harlem"],
        "latitude": [40.8],
        "longitude": [-73.9],
        "room_type": ["Private room"],
        "price": [100],
        "minimum_nights": [2],
        "number_of_reviews": [5],
        "last_review": [pd.Timestamp("2019-01-15")],
        "reviews_per_month": [1.5],
        "calculated_host_listings_count": [1],
        "availability_365": [100],
        "price_category": ["Budget"],
        "stay_type": ["Short Stay"],
        "host_type": ["Single Listing"],
        "has_reviews": [True]
    })

    # Temporarily use the test table
    original_table = "airbnb_listings"

    # Test loader using the test table
    loaded_count = load_data(test_df, table_name="airbnb_listings_test")

    assert loaded_count == 1

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM airbnb_listings_test WHERE id = 999999"
    )

    result = cursor.fetchone()[0]

    assert result == 1

    cursor.close()
    connection.close()
