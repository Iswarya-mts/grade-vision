from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "dataset" / "student_data.csv"
PROCESSED_DATASET_PATH = PROJECT_ROOT / "data" / "processed_student_data.csv"
ROW_LIMIT = 10
SECRET_KEY = "edutrack-development-only"
