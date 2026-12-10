
import pandas as pd

from src.loading.database import get_db_connection
from src.audit.logger import get_logger

logger = get_logger(__name__)


def load_data(df, table_name="airbnb_listings"):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        columns = list(df.columns)

        column_names = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))

        query = f"""
            INSERT INTO {table_name} ({column_names})
            VALUES ({placeholders})
        """

        records = []

        for row in df.itertuples(index=False, name=None):
            cleaned_row = []

            for value in row:
                if pd.isna(value):
                    value = None
                elif hasattr(value, "to_pydatetime"):
                    value = value.to_pydatetime()
                elif hasattr(value, "item"):
                    value = value.item()

                cleaned_row.append(value)

            records.append(tuple(cleaned_row))

        cursor.executemany(query, records)
        connection.commit()

        logger.info("Successfully loaded %d records", len(records))

        return len(records)

    except Exception:
        connection.rollback()
        logger.exception("Data loading failed")
        raise

    finally:
        cursor.close()
        connection.close()
