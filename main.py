import pandas as pd
import json
import os

# -----------------------------------
# Configuration
# -----------------------------------

METRIC_LABELS = {
    "steps": "Physical activity",
    "sleep_hours": "Sleep duration",
    "screen_time_hours": "Screen time",
    "deep_work_hours": "Deep work",
    "exercise_minutes": "Exercise activity"
}

METRICS = [
    "steps",
    "sleep_hours",
    "screen_time_hours",
    "deep_work_hours",
    "exercise_minutes"
]

# -----------------------------------
# Trend Detection
# -----------------------------------

def detect_trend(series):

    first_half = series.iloc[:len(series)//2].mean()

    second_half = series.iloc[len(series)//2:].mean()

    change = (
        (second_half - first_half)
        / first_half
    ) * 100

    if change > 10:
        trend = "increasing"

    elif change < -10:
        trend = "decreasing"

    else:
        trend = "stable"

    return (
        trend,
        float(round(change, 2)),
        float(round(first_half, 2)),
        float(round(second_half, 2))
    )

# -----------------------------------
# Evidence Sufficiency
# -----------------------------------

def has_sufficient_evidence(series):

    return len(series) >= 14

# -----------------------------------
# Confidence Scoring
# -----------------------------------

def calculate_confidence(trend, change):

    change = abs(change)

    if trend == "stable":

        if change < 3:
            return 0.90

        elif change < 7:
            return 0.75

        else:
            return 0.60

    if change >= 30:
        return 0.95

    elif change >= 20:
        return 0.85

    elif change >= 10:
        return 0.75

    return 0.60

# -----------------------------------
# Anomaly Detection
# -----------------------------------

def detect_anomalies(series, dates):

    mean = series.mean()
    std = series.std()

    anomalies = []

    if std == 0:
        return anomalies

    for i in range(len(series)):

        value = series.iloc[i]

        z_score = abs(
            (value - mean) / std
        )

        if z_score > 1.5:

            anomalies.append({
                "date": dates.iloc[i],
                "value": float(round(value, 2)),
                "z_score": float(round(z_score, 2)),
                "mean": float(round(mean, 2))
            })

    return anomalies

# -----------------------------------
# Anomaly Insight Generation
# -----------------------------------
def generate_anomaly_insight(
    metric,
    value,
    mean,
    date
):

    label = METRIC_LABELS[metric]

    direction = (
        "high"
        if value > mean
        else "low"
    )

    return (
        f"Unusually {direction} "
        f"{label.lower()} detected on "
        f"{date.date()}. "
        f"Evidence: value was "
        f"{float(round(value,2))} compared "
        f"to a typical value of "
        f"{float(round(mean,2))}."
    )

# -----------------------------------
# Insight Generation
# -----------------------------------

def generate_insight(
    metric,
    trend,
    change,
    first_avg,
    second_avg
):

    label = METRIC_LABELS[metric]

    if trend == "stable":

        return (
            f"{label} remained stable. "
            f"Evidence: average changed from "
            f"{first_avg} to {second_avg} "
            f"({change:.2f}%)."
        )

    elif trend == "increasing":

        return (
            f"{label} increased over the observation period. "
            f"Evidence: average changed from "
            f"{first_avg} to {second_avg} "
            f"({change:.2f}%)."
        )

    else:

        return (
            f"{label} decreased over the observation period. "
            f"Evidence: average changed from "
            f"{first_avg} to {second_avg} "
            f"({abs(change):.2f}%)."
        )

# -----------------------------------
# Load Data
# -----------------------------------

def main():

    df = pd.read_csv(
        "data/Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv"
    )

    df["date"] = pd.to_datetime(df["date"])

    all_results = []

    # -----------------------------------
    # Analyze Users
    # -----------------------------------

    for user in df["user_id"].unique():

        print("\n" + "=" * 70)
        print(f"USER: {user}")

        user_results = {
        "user_id": user,
        "insights": []
        }

        user_data = (
            df[df["user_id"] == user]
            .sort_values("date")
        )

        for metric in METRICS:

            series = user_data[metric]

            # Evidence Sufficiency Check
            if not has_sufficient_evidence(series):

                print(
                    f"• Insufficient evidence for "
                    f"{METRIC_LABELS[metric]}"
                )

                continue

            trend, change, first_avg, second_avg = detect_trend(
                series
            )

            insight = generate_insight(
                metric,
                trend,
                change,
                first_avg,
                second_avg
            )

            confidence = calculate_confidence(
                trend,
                change
            )

            metric_result = {
                "metric": metric,
                "insight": insight,
                "trend": trend,
                "confidence": confidence,
                "evidence": {
                    "before": float(round(first_avg, 2)),
                    "after": float(round(second_avg, 2)),
                    "change_percent": float(round(change, 2))
                },
                "anomalies": []
            }
    
            anomalies = detect_anomalies(
                series,
                user_data["date"]
            )

            print(f"\n• {insight}")
            print(f"Confidence: {confidence}")

            if anomalies:

                print("Anomalies Detected:")

                for anomaly in anomalies:

                    anomaly_text = generate_anomaly_insight(
                        metric,
                        anomaly["value"],
                        anomaly["mean"],
                        anomaly["date"]
                    )

                    metric_result["anomalies"].append(
                        {
                            "date": str(anomaly["date"].date()),
                            "value": float(anomaly["value"]),
                            "z_score": float(anomaly["z_score"]),
                            "insight": anomaly_text
                        }
                    )

                    print("   ", anomaly_text)
            
            user_results["insights"].append(
                metric_result
            )
        
        all_results.append(
            user_results
        )

                        
    os.makedirs(
        "results",
        exist_ok=True
    )

    with open(
        "results/insights.json",
        "w"
    ) as f:

        json.dump(
            all_results,
            f,
            indent=4
        )

    print(
        "\nResults saved to results/insights.json"
    )         

if __name__ == "__main__":
    main()