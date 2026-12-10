import pandas as pd

from backend.config import DATASET_PATH, ROW_LIMIT


def load_student_data(path=DATASET_PATH, row_limit=ROW_LIMIT) -> pd.DataFrame:
    frame = pd.read_csv(path)
    return frame.head(row_limit).copy()


def get_dataset_profile(frame: pd.DataFrame) -> dict:
    return {
        "rows": int(frame.shape[0]),
        "columns": int(frame.shape[1]),
        "missing_values": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
        "column_names": frame.columns.tolist(),
        "data_types": {column: str(dtype) for column, dtype in frame.dtypes.items()},
    }
