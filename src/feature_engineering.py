import pandas as pd


def get_renewals_next_90_days(accounts):

    accounts["contract_end_date"] = pd.to_datetime(
        accounts["contract_end_date"]
    )

    reference_date = pd.Timestamp("2026-04-01")

    cutoff = reference_date + pd.Timedelta(days=90)

    renewals = accounts[
        (accounts["contract_end_date"] >= reference_date)
        &
        (accounts["contract_end_date"] <= cutoff)
    ]

    return renewals


import pandas as pd


def build_usage_features(usage):

    usage = usage.sort_values(
        ["account_id", "month"]
    )

    feature_rows = []

    for account_id, group in usage.groupby("account_id"):

        group = group.sort_values("month")

        first_api = group["api_calls"].iloc[0]
        last_api = group["api_calls"].iloc[-1]

        first_users = group["active_users"].iloc[0]
        last_users = group["active_users"].iloc[-1]

        first_workflow = group["workflows_triggered"].iloc[0]
        last_workflow = group["workflows_triggered"].iloc[-1]

        api_change_pct = (
            (last_api - first_api)
            / first_api
        ) * 100

        user_change_pct = (
            (last_users - first_users)
            / first_users
        ) * 100

        workflow_change_pct = (
            (last_workflow - first_workflow)
            / first_workflow
        ) * 100

        latest_sdk = group["sdk_version"].iloc[-1]
        sdk_risk = (
            1
            if str(latest_sdk).startswith("v3")
            else 0
        )

        feature_rows.append({

            "account_id": account_id,

            "api_change_pct": round(
                api_change_pct, 2
            ),

            "user_change_pct": round(
                user_change_pct, 2
            ),

            "workflow_change_pct": round(
                workflow_change_pct, 2
            ),

            "latest_sdk": latest_sdk,

            "sdk_risk": sdk_risk

        })

    return pd.DataFrame(feature_rows)

def build_ticket_features(tickets):

    feature_rows = []

    for account_id, group in tickets.groupby("account_id"):

        critical_count = (
            group["priority"]
            .astype(str)
            .str.upper()
            .isin(["P1", "HIGH", "CRITICAL"])
            .sum()
        )

        avg_resolution = (
            group["resolution_time_hours"]
            .mean()
        )

        open_count = (
            group["status"]
            .astype(str)
            .str.lower()
            .eq("open")
            .sum()
        )

        total_tickets = len(group)

        feature_rows.append({

            "account_id": account_id,

            "total_tickets": total_tickets,

            "critical_tickets": critical_count,

            "avg_resolution_time":
                round(avg_resolution, 2),

            "open_tickets": open_count

        })

    return pd.DataFrame(feature_rows)

def build_nps_features(nps):

    nps = nps.copy()

    nps["nps_risk"] = nps["score"].apply(
        lambda x:
            3 if x <= 6
            else 2 if x <= 8
            else 1
    )

    return nps[
        [
            "account_id",
            "score",
            "nps_risk"
        ]
    ]