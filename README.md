# Behavioral Insight Engine

## What this project does

For this task, I built a system that analyzes behavioral data and generates insights for each user.

The system looks at trends in:

* Steps
* Sleep hours
* Screen time
* Deep work hours
* Exercise minutes

It also detects unusual observations and generates explanations for why they were flagged.

---

## How I approached the problem

My goal was to build something simple and explainable rather than using a complex machine learning model.

For trend detection, I compared the average value in the first half of the data with the average value in the second half.

If the change was:

* Greater than 10% → Increasing
* Less than -10% → Decreasing
* Otherwise → Stable

I chose this approach because it is easy to understand and easy to justify.

---

## Anomaly Detection

To find unusual behavior, I used Z-scores.

For each metric, I calculated the mean and standard deviation. Any observation with a Z-score greater than 1.5 was marked as an anomaly.

For every anomaly, the system generates a short explanation showing the value and the user's typical behavior.

---

## Confidence Scores

Every insight includes a confidence score.

The score is based on how large the observed change is. Larger changes receive higher confidence because the evidence is stronger.

Stable behaviors receive confidence scores based on how close the change is to zero.

---

## Evidence Sufficiency

I added a simple evidence check before generating insights.

If there are fewer than 14 observations, the system does not generate an insight.

This prevents the system from making claims based on very limited data.

---

## Running the Project

Install dependencies:

pip install -r requirements.txt

Run:

python main.py

The output is saved to:

results/insights.json

---

## Limitations

There are several limitations to this approach:

* Trends are based only on comparing two halves of the dataset.
* The system does not account for weekly or seasonal patterns.
* Confidence scores are rule-based.
* Anomaly detection is based only on statistical deviation.
* Relationships between different metrics are not analyzed.

Given the scope of the assessment, I prioritized simplicity, explainability, and reliability over complexity.
