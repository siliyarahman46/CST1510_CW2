import pandas as pd

from app_model.ai import build_data_summary


def test_empty_dataset():
    df = pd.DataFrame()
    assert build_data_summary(df) == "The dataset is empty."


def test_summary_row_count():
    df = pd.DataFrame({"cases": [100, 200, 300]})
    summary = build_data_summary(df)
    assert "Number of rows: 3" in summary


def test_summary_average():
    df = pd.DataFrame({"cases": [100, 200, 300]})
    summary = build_data_summary(df)
    assert "average 200.00" in summary