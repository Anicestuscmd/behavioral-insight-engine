import pandas as pd
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from main import (
    detect_trend,
    calculate_confidence,
    has_sufficient_evidence,
    detect_anomalies
)


def test_increasing_trend():

    series = pd.Series(
        [10, 20, 30, 40, 50, 60]
    )

    trend, _, _, _ = detect_trend(series)

    assert trend == "increasing"


def test_decreasing_trend():

    series = pd.Series(
        [60, 50, 40, 30, 20, 10]
    )

    trend, _, _, _ = detect_trend(series)

    assert trend == "decreasing"


def test_stable_trend():

    series = pd.Series(
        [10, 10, 10, 10, 10, 10]
    )

    trend, _, _, _ = detect_trend(series)

    assert trend == "stable"


def test_confidence_scoring():

    confidence = calculate_confidence(
        "increasing",
        35
    )

    assert confidence == 0.95


def test_evidence_sufficiency():

    series = pd.Series(
        range(15)
    )

    assert has_sufficient_evidence(series) is True


def test_anomaly_detection():

    series = pd.Series(
        [10, 11, 10, 12, 11, 50]
    )

    dates = pd.date_range(
        start="2026-01-01",
        periods=6
    )

    anomalies = detect_anomalies(
        series,
        pd.Series(dates)
    )

    assert len(anomalies) > 0

