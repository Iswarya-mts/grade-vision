import pandas as pd


def correlation_matrix(frame: pd.DataFrame) -> dict:
    columns = ["G1", "G2", "G3", "studytime", "failures", "absences", "health", "freetime", "goout"]
    matrix = frame[columns].corr(numeric_only=True).round(3)
    return matrix.to_dict()


def grouped_analysis(frame: pd.DataFrame) -> dict:
    return {
        "gender": frame.groupby("sex", observed=True)["G3"].agg(["count", "mean"]).round(2).to_dict("index"),
        "family_support": frame.groupby("famsup", observed=True)["G3"].agg(["count", "mean"]).round(2).to_dict("index"),
        "internet": frame.groupby("internet", observed=True)["G3"].agg(["count", "mean"]).round(2).to_dict("index"),
        "study_time": frame.groupby("studytime", observed=True)["G3"].agg(["count", "mean"]).round(2).to_dict("index"),
        "failures": frame.groupby("failures", observed=True)["G3"].agg(["count", "mean"]).round(2).to_dict("index"),
    }
