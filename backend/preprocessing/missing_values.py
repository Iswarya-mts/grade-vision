import pandas as pd


def missing_value_report(frame: pd.DataFrame) -> dict:
    return {
        "total_missing": int(frame.isna().sum().sum()),
        "missing_by_column": frame.isna().sum()[lambda counts: counts > 0].to_dict(),
    }
