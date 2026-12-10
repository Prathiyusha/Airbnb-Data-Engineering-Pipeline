
import pandas as pd
from pathlib import Path

from src.audit.rejection_handler import save_rejected_records


def test_save_rejected_records():
    rejected_df = pd.DataFrame({
        "id": [101],
        "name": ["Invalid Listing"],
        "rejection_reason": ["invalid_price;"]
    })

    save_rejected_records(rejected_df)

    output_file = Path("data/rejected/rejected_records.csv")

    assert output_file.exists()

    saved_df = pd.read_csv(output_file)

    assert len(saved_df) == 1
    assert saved_df.iloc[0]["id"] == 101
    assert saved_df.iloc[0]["rejection_reason"] == "invalid_price;"
