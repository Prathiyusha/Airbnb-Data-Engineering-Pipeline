
from src.ingestion.reader import read_raw_data


def test_read_raw_data():
    df = read_raw_data("data/raw/AB_NYC_2019.csv")

    assert not df.empty
    assert len(df) == 48895
    assert "id" in df.columns
