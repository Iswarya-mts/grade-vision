import pandas as pd


def generate_insights(frame: pd.DataFrame) -> list[str]:
    highest = frame.loc[frame["G3"].idxmax()]
    lowest = frame.loc[frame["G3"].idxmin()]
    return [
        f"The 10 selected students have an average final grade of {frame['G3'].mean():.2f}.",
        f"Final grade ranges from {int(frame['G3'].min())} to {int(frame['G3'].max())}.",
        f"The highest final grade is {int(highest['G3'])}; the lowest is {int(lowest['G3'])}.",
        f"Average study time category is {frame['studytime'].mean():.2f}.",
        f"Average absence count is {frame['absences'].mean():.2f}.",
        f"The G1-G3 correlation is {frame[['G1', 'G3']].corr().iloc[0, 1]:.3f}.",
        f"The G2-G3 correlation is {frame[['G2', 'G3']].corr().iloc[0, 1]:.3f}.",
        "These observations describe only the selected 10 rows and are not generalizable.",
    ]
