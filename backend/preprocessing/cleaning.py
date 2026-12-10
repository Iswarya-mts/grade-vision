import pandas as pd

from backend.preprocessing.missing_values import missing_value_report
from backend.preprocessing.duplicates import duplicate_report


def clean_student_data(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    cleaned = frame.copy()
    cleaned = cleaned.drop_duplicates().dropna()

    report = {
        "missing_values": missing_value_report(frame),
        "duplicates": duplicate_report(frame),
        "rows_before": int(frame.shape[0]),
        "rows_after": int(cleaned.shape[0]),
    }
    return cleaned.reset_index(drop=True), report
