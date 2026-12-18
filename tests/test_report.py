import json

import pytest

from fieldcheck.cli import main


def test_report_contains_expected_summary(tmp_path):
    output = tmp_path / "report.json"

    status = main(
        [
            "data/tiny.csv",
            "--output",
            str(output),
        ]
    )

    assert status == 0
    assert output.exists()

    result = json.loads(output.read_text())

    assert result["n_total"] == 8
    assert result["n_valid"] == 4
    assert result["mean_ndvi"] == pytest.approx(0.25)


def test_report_rejects_all_invalid_input(tmp_path):
    output = tmp_path / "invalid_report.json"

    status = main(
        [
            "data/all_invalid.csv",
            "--output",
            str(output),
        ]
    )

    assert status == 2
    assert not output.exists()
