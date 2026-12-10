
from pathlib import Path

from src.ingestion.reader import read_raw_data
from src.validation.validator import validate_data
from src.transformation.cleaner import clean_data
from src.transformation.transformer import transform_data
from src.loading.loader import load_data
from src.audit.rejection_handler import save_rejected_records
from src.audit.logger import get_logger
from src.audit.data_quality import generate_data_quality_report


logger = get_logger("main")

BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "data" / "raw" / "AB_NYC_2019.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def run_pipeline():

    try:
        logger.info("========== PIPELINE STARTED ==========")

        # 1. Ingestion
        raw_df = read_raw_data(RAW_FILE)

        # 2. Validation
        valid_df, rejected_df = validate_data(raw_df)

        # 3. Save rejected records
        save_rejected_records(rejected_df)

        # 4. Cleaning
        cleaned_df = clean_data(valid_df)

        # 5. Transformation
        transformed_df = transform_data(cleaned_df)

        # 6. Save processed data
        PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

        transformed_df.to_csv(
            PROCESSED_DIR / "processed_airbnb.csv",
            index=False
        )

        # 7. MySQL loading
        loaded_count = load_data(transformed_df)

        # 8. Data quality report
        quality_report = generate_data_quality_report(
            total_records=len(raw_df),
            valid_records=len(valid_df),
            rejected_records=len(rejected_df),
            loaded_records=loaded_count
        )

        logger.info("========== PIPELINE COMPLETED ==========")

        print("\n===== PIPELINE SUMMARY =====")
        print(f"Total input records : {len(raw_df)}")
        print(f"Valid records       : {len(valid_df)}")
        print(f"Rejected records    : {len(rejected_df)}")
        print(f"Loaded records      : {loaded_count}")

        print("\n===== DATA QUALITY REPORT =====")

        for key, value in quality_report.items():
            print(f"{key}: {value}")

    except Exception:
        logger.exception("Pipeline execution failed")
        raise


if __name__ == "__main__":
    run_pipeline()
