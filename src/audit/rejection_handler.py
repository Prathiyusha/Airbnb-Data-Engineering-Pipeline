
from pathlib import Path

from src.audit.logger import get_logger

logger = get_logger(__name__)


def save_rejected_records(rejected_df):
    output_dir = Path("data/rejected")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "rejected_records.csv"

    # Save even when there are no rejected records,
    # so an old rejection file is not mistaken for current results.
    rejected_df.to_csv(output_file, index=False)

    if rejected_df.empty:
        logger.info("No rejected records found")
    else:
        logger.warning(
            "Saved %d rejected records to %s",
            len(rejected_df),
            output_file
        )
