import pandas as pd


def summarize_grades(frame: pd.DataFrame) -> dict:
    return {
        "G1": _grade_summary(frame["G1"]),
        "G2": _grade_summary(frame["G2"]),
        "G3": _grade_summary(frame["G3"]),
    }


def _grade_summary(series: pd.Series) -> dict:
    return {
        "mean": round(float(series.mean()), 2),
        "median": float(series.median()),
        "minimum": int(series.min()),
        "maximum": int(series.max()),
        "standard_deviation": round(float(series.std()), 2),
    }
