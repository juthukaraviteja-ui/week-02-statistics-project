# Week 02 - Statistics and Data Analysis

## Project overview
This project demonstrates paired numerical data, descriptive statistics, covariance,
Pearson correlation, an outlier experiment, and safe handling of a constant vector.

## Data provenance
The dataset is a self-created synthetic sample of 8 paired observations. It is invented
for learning and is not collected from real students or an external file.

## Dataset
- `study_hours = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]`
- `quiz_marks = [42, 48, 55, 62, 68, 74, 81, 88]`

## Requirements
- Python 3.9 or newer
- NumPy

## How to run
1. Install Python.
2. Open a terminal in this project folder.
3. Install the dependency: `python -m pip install -r requirements.txt`
4. Run: `python main.py`
5. Open the `outputs/` folder to view generated results.

## Experiments included
1. Display two equal-length vectors containing paired observations.
2. Calculate count, mean, median, population variance, population standard deviation,
   minimum, maximum, and range for quiz marks.
3. Calculate population covariance and Pearson correlation between study hours and marks.
4. Change one study-hours value from `5.0` to `25.0` and compare mean, median,
   variance, and standard deviation before and after.
5. Test the constant vector `[5, 5, 5, 5, 5, 5, 5, 5]`.
   Its standard deviation is zero, so Pearson correlation is undefined. The program
   handles this case without dividing by zero.

## Key observations
- The mean uses every observation and can be affected by an extreme value.
- The median is more resistant to a single extreme value.
- Variance and standard deviation describe spread; population variance is used here
  (`ddof=0`).
- Pearson correlation is only defined here when both vectors vary.
- Correlation describes association and does not prove causation.

## Folder structure
```text
week-02/
├── main.py
├── README.md
├── requirements.txt
├── data/
│   └── sample_data.csv
└── outputs/
    └── (generated after running main.py)
```

## Note about assignment alignment
This project is based on the clarification screenshot provided: the 8-value paired
sample, outlier test, constant-vector test, README data provenance, and reproducible
outputs. Check the full Sheet 5 acceptance criteria and Sheet 3 walkthrough from your
course before final submission, because those full sheets were not included in the
screenshots provided here.
