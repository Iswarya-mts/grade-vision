import json
from pathlib import Path

from backend.analysis.exploration import summarize_grades
from backend.analysis.insights import generate_insights
from backend.analysis.statistical_analysis import correlation_matrix, grouped_analysis
from backend.config import PROCESSED_DATASET_PATH
from backend.data.load_data import get_dataset_profile, load_student_data
from backend.preprocessing.cleaning import clean_student_data
from backend.preprocessing.transformation import transform_student_data


def run_analysis() -> dict:
    source = load_student_data()
    cleaned, cleaning_report = clean_student_data(source)
    processed = transform_student_data(cleaned)

    PROCESSED_DATASET_PATH.parent.mkdir(parents=True, exist_ok=True)
    processed.to_csv(PROCESSED_DATASET_PATH, index=False)

    result = {
        "dataset_profile": get_dataset_profile(source),
        "cleaning_report": cleaning_report,
        "grade_summary": summarize_grades(processed),
        "correlations": correlation_matrix(processed),
        "grouped_analysis": grouped_analysis(processed),
        "insights": generate_insights(processed),
        "processed_rows": int(processed.shape[0]),
        "processed_columns": int(processed.shape[1]),
    }

    report_path = Path("reports") / "analysis_summary.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


if __name__ == "__main__":
    print(json.dumps(run_analysis(), indent=2))
