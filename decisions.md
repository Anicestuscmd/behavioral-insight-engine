# decisions.md

## Overview

The goal of this project was to build a behavioral insight engine that could generate explainable insights from behavioral data while remaining simple and easy to understand.

I chose rule-based methods instead of machine learning models because the dataset is relatively small and the assessment emphasizes explainability and reasoning.

---

## Trend Detection

For trend detection, I compared the average value in the first half of the observations with the average value in the second half.

I considered:

* More than 10% increase → Increasing
* More than 10% decrease → Decreasing
* Otherwise → Stable

I chose this approach because it is simple, transparent, and easy to explain. More advanced methods such as regression analysis could have been used, but I wanted to prioritize interpretability.

---

## Confidence Scoring

I used a rule-based confidence score.

The main assumption is that larger behavioral changes provide stronger evidence for a trend.

For example:

* Small changes receive lower confidence
* Large changes receive higher confidence

For stable behaviors, confidence depends on how close the observed change is to zero.

This approach is not statistically rigorous, but it provides a simple and explainable confidence estimate.

---

## Anomaly Detection

I used Z-score based anomaly detection.

For each metric:

1. Calculate the mean
2. Calculate the standard deviation
3. Compute the Z-score for each observation

Observations with a Z-score greater than 1.5 are treated as anomalies.

I selected 1.5 instead of a larger threshold because the dataset is small and I wanted to detect potentially meaningful deviations without being overly restrictive.

---

## Evidence Sufficiency

The system requires at least 14 observations before generating insights.

If there is insufficient data, the system abstains instead of making a claim.

This was added to reduce the chance of producing misleading insights from limited evidence.

---

## Assumptions

* Data is already cleaned and formatted correctly.
* Dates are ordered chronologically after sorting.
* Behavioral changes larger than 10% are meaningful.
* User behavior can be summarized using averages.

---

## Failure Modes and Limitations

Some situations where the system may perform poorly:

* Gradual trends that do not exceed the 10% threshold.
* Seasonal or weekly behavioral patterns.
* Relationships between multiple metrics.
* Outliers that influence averages.
* Confidence scores are heuristic rather than statistically derived.

These limitations were accepted in exchange for simplicity and explainability.
