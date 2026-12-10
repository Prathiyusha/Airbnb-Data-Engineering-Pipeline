
from src.audit.data_quality import generate_data_quality_report


def test_data_quality_report():

    report = generate_data_quality_report(
        total_records=100,
        valid_records=90,
        rejected_records=10,
        loaded_records=90
    )

    assert report["total_records"] == 100
    assert report["valid_records"] == 90
    assert report["rejected_records"] == 10
    assert report["loaded_records"] == 90
    assert report["rejection_percentage"] == 10.0
    assert report["reconciliation_status"] == "PASSED"


def test_data_quality_reconciliation_failure():

    report = generate_data_quality_report(
        total_records=100,
        valid_records=90,
        rejected_records=10,
        loaded_records=85
    )

    assert report["reconciliation_status"] == "FAILED"
