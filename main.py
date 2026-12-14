"""
Week 02 - Statistics and Data Analysis
Run: python main.py

This project uses a self-created synthetic dataset. No external file is required.
"""
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"
OUTPUTS.mkdir(exist_ok=True)

study_hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0], dtype=float)
quiz_marks = np.array([42, 48, 55, 62, 68, 74, 81, 88], dtype=float)


def safe_pearson_correlation(x, y):
    """Return Pearson correlation, or None when either vector is constant."""
    if len(x) != len(y):
        raise ValueError("Both vectors must have the same length.")
    if len(x) < 2:
        return None
    if np.std(x) == 0 or np.std(y) == 0:
        return None  # Avoid division by zero for a constant vector.
    return float(np.corrcoef(x, y)[0, 1])


def describe(values):
    """Descriptive statistics using population variance and std deviation."""
    return {
        "count": int(len(values)),
        "mean": float(np.mean(values)),
        "median": float(np.median(values)),
        "variance": float(np.var(values)),  # ddof=0: population variance
        "standard_deviation": float(np.std(values)),  # population std dev
        "minimum": float(np.min(values)),
        "maximum": float(np.max(values)),
        "range": float(np.ptp(values)),
    }


def save_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    print("\\nWEEK 02 - STATISTICS AND DATA ANALYSIS")
    print("=" * 45)

    # 1. Vectors and paired observations
    print("\\n1) PAIRED DATA")
    print("study_hours:", study_hours.tolist())
    print("quiz_marks: ", quiz_marks.tolist())
    print("Number of paired observations:", len(study_hours))

    # 2. Descriptive statistics
    print("\\n2) DESCRIPTIVE STATISTICS FOR QUIZ MARKS")
    original = describe(quiz_marks)
    for key, value in original.items():
        print(f"{key:22s}: {value:.4f}" if isinstance(value, float)
              else f"{key:22s}: {value}")

    # 3. Covariance and correlation
    covariance = float(np.cov(study_hours, quiz_marks, ddof=0)[0, 1])
    correlation = safe_pearson_correlation(study_hours, quiz_marks)
    print("\\n3) RELATIONSHIP BETWEEN STUDY HOURS AND QUIZ MARKS")
    print(f"Population covariance: {covariance:.4f}")
    print(f"Pearson correlation:   {correlation:.4f}" if correlation is not None
          else "Pearson correlation: undefined")

    # 4. Outlier experiment: change the last study-hours value from 5 to 25.
    changed_hours = study_hours.copy()
    changed_hours[-1] = 25.0
    changed_marks = quiz_marks.copy()
    before = describe(study_hours)
    after = describe(changed_hours)
    print("\\n4) OUTLIER EXPERIMENT (study_hours: 5.0 -> 25.0)")
    print(f"{'Measure':24s}{'Before':>12s}{'After':>12s}")
    for key in ("mean", "median", "variance", "standard_deviation"):
        print(f"{key:24s}{before[key]:12.4f}{after[key]:12.4f}")
    print("Observation: the mean and spread change strongly; the median is more resistant.")

    # 5. Constant vector test
    constant = np.array([5, 5, 5, 5, 5, 5, 5, 5], dtype=float)
    constant_std = float(np.std(constant))
    constant_corr = safe_pearson_correlation(constant, quiz_marks)
    print("\\n5) CONSTANT VECTOR TEST")
    print("Constant vector:", constant.tolist())
    print(f"Standard deviation: {constant_std:.4f}")
    print("Correlation with quiz_marks:",
          "undefined (constant vector; division by zero avoided)"
          if constant_corr is None else f"{constant_corr:.4f}")

    # 6. Export reproducible outputs
    save_csv(
        OUTPUTS / "paired_data.csv",
        ["study_hours", "quiz_marks"],
        zip(study_hours.tolist(), quiz_marks.tolist())
    )
    save_csv(
        OUTPUTS / "outlier_comparison.csv",
        ["measure", "before", "after"],
        [[key, before[key], after[key]]
         for key in ("mean", "median", "variance", "standard_deviation")]
    )
    with (OUTPUTS / "results.txt").open("w", encoding="utf-8") as f:
        f.write("WEEK 02 - STATISTICS AND DATA ANALYSIS\\n")
        f.write(f"Population covariance: {covariance:.4f}\\n")
        f.write(f"Pearson correlation: {correlation:.4f}\\n")
        f.write(f"Constant vector standard deviation: {constant_std:.4f}\\n")
        f.write("Constant-vector correlation: undefined (division by zero avoided)\\n")
        f.write("\\nOriginal quiz-mark statistics:\\n")
        for key, value in original.items():
            f.write(f"{key}: {value}\\n")
        f.write("\\nOutlier comparison (study_hours 5.0 -> 25.0):\\n")
        for key in ("mean", "median", "variance", "standard_deviation"):
            f.write(f"{key}: {before[key]:.4f} -> {after[key]:.4f}\\n")

    print("\\n6) FILES SAVED")
    print("Check the outputs/ folder for CSV and text results.")
    print("\\nProject completed successfully.")


if __name__ == "__main__":
    main()
