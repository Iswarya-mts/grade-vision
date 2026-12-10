import pandas as pd


def duplicate_report(frame: pd.DataFrame) -> dict:
    duplicates = frame.duplicated(keep=False)
    return {
        "duplicate_row_count": int(duplicates.sum()),
        "duplicate_rows": frame.loc[duplicates].to_dict(orient="records"),
    }
