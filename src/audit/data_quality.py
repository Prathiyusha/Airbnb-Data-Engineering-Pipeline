
from src.audit.logger import get_logger

logger = get_logger(__name__)


def generate_data_quality_report(
    total_records,
    valid_records,
    rejected_records,
    loaded_records
):
    rejection_percentage = (
        (rejected_records / total_records) * 100
        if total_records > 0 else 0
    )

    reconciliation_passed = (
        total_records == valid_records + rejected_records
        and valid_records == loaded_records
    )

    report = {
        "total_records": total_records,
        "valid_records": valid_records,
        "rejected_records": rejected_records,
        "loaded_records": loaded_records,
        "rejection_percentage": round(rejection_percentage, 2),
        "reconciliation_status": (
            "PASSED" if reconciliation_passed else "FAILED"
        )
    }

    if reconciliation_passed:
        logger.info("Data quality reconciliation passed")
    else:
        logger.error("Data quality reconciliation failed")

    return report
