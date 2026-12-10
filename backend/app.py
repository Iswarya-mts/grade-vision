from pathlib import Path

from flask import Flask, jsonify, send_from_directory

from backend.analysis.insights import generate_insights
from backend.analysis.statistical_analysis import correlation_matrix, grouped_analysis
from backend.analysis.exploration import summarize_grades
from backend.data.load_data import get_dataset_profile, load_student_data
from backend.preprocessing.cleaning import clean_student_data
from backend.preprocessing.transformation import transform_student_data
from backend.visualization.charts import generate_charts


PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"

app = Flask(__name__)


def get_processed_data():
    source = load_student_data()
    cleaned, cleaning_report = clean_student_data(source)
    processed = transform_student_data(cleaned)
    return source, cleaned, processed, cleaning_report


@app.route("/")
def dashboard():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/style.css")
def styles():
    return send_from_directory(FRONTEND_DIR, "style.css")


@app.route("/dashboard.js")
def scripts():
    return send_from_directory(FRONTEND_DIR, "dashboard.js")


@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory(FRONTEND_DIR / "assets", filename)


@app.route("/api/overview")
def overview():
    source, cleaned, processed, cleaning_report = get_processed_data()
    charts = generate_charts(processed)
    g3 = processed["G3"]
    return jsonify({
        "total_students": int(processed.shape[0]),
        "average_final_grade": round(float(g3.mean()), 2),
        "highest_final_grade": int(g3.max()),
        "lowest_final_grade": int(g3.min()),
        "gender_distribution": processed["sex"].value_counts().to_dict(),
        "grade_distribution": processed["grade_band"].value_counts().to_dict(),
        "study_time": processed["studytime"].value_counts().sort_index().to_dict(),
        "absences": processed[["student_id", "absences"]].to_dict(orient="records"),
        "family_support": processed["famsup"].value_counts().to_dict(),
        "internet": processed["internet"].value_counts().to_dict(),
        "grade_summary": summarize_grades(processed),
        "correlations": correlation_matrix(processed),
        "grouped_analysis": grouped_analysis(processed),
        "insights": generate_insights(processed),
        "dataset_profile": get_dataset_profile(source),
        "cleaning_report": cleaning_report,
        "charts": charts,
    })


@app.route("/api/students")
def students():
    _, _, processed, _ = get_processed_data()
    columns = [
        "student_id", "sex", "age", "studytime", "failures", "famsup",
        "internet", "absences", "G1", "G2", "G3", "average_grade", "grade_band",
    ]
    return jsonify(processed[columns].to_dict(orient="records"))


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "row_limit": 10})


if __name__ == "__main__":
    app.run(debug=True)
