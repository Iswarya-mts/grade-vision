from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from backend.config import PROCESSED_DATASET_PATH


CHART_DIR = Path("frontend") / "assets"
BLUE = "#315efb"
COBALT = "#1d4ed8"
PERIWINKLE = "#7aa2f7"
NAVY = "#102a43"
ICE = "#edf4ff"


def generate_charts(frame: pd.DataFrame = None) -> dict[str, str]:
    if frame is None:
        frame = pd.read_csv(PROCESSED_DATASET_PATH).head(10)

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    charts = {}
    plt.rcParams.update({
        "axes.facecolor": "#fbfcff",
        "figure.facecolor": "white",
        "axes.edgecolor": "#dce5f2",
        "axes.labelcolor": NAVY,
        "xtick.color": "#667085",
        "ytick.color": "#667085",
        "text.color": NAVY,
        "font.family": "DejaVu Sans",
    })

    charts["grades"] = _save_chart(
        "grades.png",
        lambda ax: (
            ax.plot(range(1, len(frame) + 1), frame["G1"], marker="o", color=PERIWINKLE, linewidth=2, label="G1"),
            ax.plot(range(1, len(frame) + 1), frame["G2"], marker="o", color=BLUE, linewidth=2.5, label="G2"),
            ax.plot(range(1, len(frame) + 1), frame["G3"], marker="o", color=COBALT, linewidth=3, label="G3"),
            ax.set(title="Academic grades for selected students", xlabel="Student", ylabel="Grade"),
            ax.set_xticks(range(1, len(frame) + 1)),
            ax.legend(),
        ),
    )
    charts["gender"] = _count_chart(frame, "sex", "gender_distribution.png", "Gender distribution")
    charts["study_time"] = _count_chart(frame, "studytime", "study_time.png", "Study time distribution")
    charts["absences"] = _save_chart(
        "absences.png",
        lambda ax: (
            ax.bar(frame.index + 1, frame["absences"], color=BLUE),
            ax.set(title="Absences per selected student", xlabel="Student", ylabel="Absences"),
            ax.set_xticks(frame.index + 1),
        ),
    )
    charts["family_support"] = _count_chart(
        frame, "famsup", "family_support.png", "Family support distribution"
    )
    charts["grade_distribution"] = _save_chart(
        "grade_distribution.png",
        lambda ax: (
            ax.hist(frame["G3"], bins=range(0, 21, 2), edgecolor="white", color=COBALT),
            ax.set(title="Final grade distribution", xlabel="Final grade", ylabel="Student count"),
        ),
    )
    return charts


def _count_chart(frame: pd.DataFrame, column: str, filename: str, title: str) -> str:
    counts = frame[column].value_counts().sort_index()
    return _save_chart(
        filename,
        lambda ax: (
            ax.bar(counts.astype(str).index, counts.values, color=BLUE),
            ax.set(title=title, xlabel=column, ylabel="Student count"),
        ),
    )


def _save_chart(filename: str, draw) -> str:
    fig, ax = plt.subplots(figsize=(8, 5))
    draw(ax)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = CHART_DIR / filename
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return f"/assets/{filename}"
