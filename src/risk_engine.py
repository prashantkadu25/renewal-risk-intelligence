import pandas as pd


def calculate_risk_score(row):

    score = 0

    # =========================
    # Usage Signals
    # =========================

    if row["api_change_pct"] < -40:
        score += 20

    if row["user_change_pct"] < -30:
        score += 15

    if row["workflow_change_pct"] < -30:
        score += 10

    # =========================
    # SDK Deprecation Risk
    # =========================

    if row["sdk_risk"] == 1:
        score += 15

    # =========================
    # Support Ticket Signals
    # =========================

    if row["critical_tickets"] >= 3:
        score += 15

    if row["open_tickets"] >= 3:
        score += 10

    # =========================
    # NPS Signals
    # =========================

    if row["nps_risk"] == 3:
        score += 15

    # =========================
    # Silent Churn Detection
    # Good NPS but declining usage
    # =========================

    if (
        row["api_change_pct"] < -30
        and row["nps_risk"] <= 2
    ):
        score += 15

    # =========================
    # CSM / LLM Signals
    # =========================

    score += (
        row.get("competitor_mentioned", 0) * 20
    )

    score += (
        row.get("budget_issue", 0) * 10
    )

    score += (
        row.get("executive_involved", 0) * 10
    )

    score += (
        row.get("renewal_concern", 0) * 20
    )

    score += (
        row.get("product_complaint", 0) * 10
    )

    score += (
        row.get("security_concern", 0) * 10
    )

    score += (
        row.get("downgrade_risk", 0) * 15
    )

    # Keep score between 0-100

    return min(score, 100)


def assign_risk_tier(score):

    if score >= 70:
        return "High"

    elif score >= 40:
        return "Medium"

    else:
        return "Low"


def score_accounts(master):

    master = master.copy()

    # Fill missing values

    numeric_cols = [
        "api_change_pct",
        "user_change_pct",
        "workflow_change_pct",
        "sdk_risk",
        "critical_tickets",
        "open_tickets",
        "nps_risk",
        "competitor_mentioned",
        "budget_issue",
        "executive_involved",
        "renewal_concern",
        "product_complaint",
        "security_concern",
        "downgrade_risk"
    ]

    for col in numeric_cols:

        if col in master.columns:
            master[col] = master[col].fillna(0)

    master["risk_score"] = master.apply(
        calculate_risk_score,
        axis=1
    )

    master["risk_tier"] = master[
        "risk_score"
    ].apply(assign_risk_tier)

    return master