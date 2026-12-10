import pandas as pd


def transform_student_data(frame: pd.DataFrame) -> pd.DataFrame:
    transformed = frame.copy()
    transformed["average_grade"] = transformed[["G1", "G2", "G3"]].mean(axis=1).round(2)
    transformed["grade_band"] = pd.cut(
        transformed["G3"],
        bins=[-1, 9, 14, 20],
        labels=["Low (0-9)", "Medium (10-14)", "High (15-20)"],
    ).astype(str)
    transformed["parent_education_average"] = (
        transformed["Medu"] + transformed["Fedu"]
    ).div(2).round(2)
    transformed["student_id"] = transformed.index + 1
    return transformed
