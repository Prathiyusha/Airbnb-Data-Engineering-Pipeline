
from pathlib import Path
import pandas as pd

from src.audit.logger import get_logger

logger = get_logger(__name__)


def read_raw_data(file_path):
    path = Path(file_path)

    logger.info("Starting data ingestion: %s", path)

    if not path.exists():
        logger.error("Dataset not found: %s", path)
        raise FileNotFoundError(f"Dataset not found: {path}")

    try:
        df = pd.read_csv(path)

        logger.info(
            "Successfully ingested %d records from %s",
            len(df),
            path.name
        )

        return df

    except pd.errors.EmptyDataError:
        logger.exception("Input CSV file is empty")
        raise ValueError("The input CSV file is empty.")

    except pd.errors.ParserError as error:
        logger.exception("CSV parsing failed")
        raise ValueError(f"Unable to parse the CSV file: {error}")
