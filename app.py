import streamlit as st
import pandas as pd

from src.ingest import load_data
from src.master_dataset import build_master_dataset
from src.risk_engine import score_accounts
from src.explain import generate_explanation

st.set_page_config(
    page_title="Renewal Risk Intelligence",
    layout="wide"
)

st.title("🚨 Renewal Risk Intelligence Dashboard")

accounts, usage, tickets, nps, notes, changelog = load_data()

master = build_master_dataset(
    accounts,
    usage,
    tickets,
    nps,
    notes
)

master = score_accounts(master)

# -------------------------
# Metrics
# -------------------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Accounts Renewing",
    len(master)
)

col2.metric(
    "High Risk",
    len(
        master[
            master["risk_tier"] == "High"
        ]
    )
)

col3.metric(
    "Medium Risk",
    len(
        master[
            master["risk_tier"] == "Medium"
        ]
    )
)

# -------------------------
# Risk Filter
# -------------------------

risk_filter = st.selectbox(
    "Select Risk Tier",
    ["All", "High", "Medium", "Low"]
)

filtered = master.copy()

if risk_filter != "All":

    filtered = filtered[
        filtered["risk_tier"] == risk_filter
    ]

# -------------------------
# Top Risk Accounts
# -------------------------

st.subheader("Top Renewal Risks")

display_cols = [
    "account_name",
    "risk_score",
    "risk_tier",
    "arr",
    "plan_tier"
]

st.dataframe(
    filtered[
        display_cols
    ].sort_values(
        "risk_score",
        ascending=False
    ),
    width="stretch"
)

# -------------------------
# Risk Distribution
# -------------------------

st.subheader("Risk Distribution")

risk_counts = (
    master["risk_tier"]
    .value_counts()
)

st.bar_chart(risk_counts)

# -------------------------
# Account Detail
# -------------------------

st.subheader("Account Detail")

selected_account = st.selectbox(
    "Choose Account",
    master["account_name"]
)

selected_row = master[
    master["account_name"] == selected_account
].iloc[0]

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Risk Score",
        selected_row["risk_score"]
    )

    st.metric(
        "Risk Tier",
        selected_row["risk_tier"]
    )

with col2:

    st.metric(
        "ARR",
        f"${selected_row['arr']:,}"
    )

    st.metric(
        "Plan",
        selected_row["plan_tier"]
    )

detail_df = pd.DataFrame(
    selected_row
).reset_index()

detail_df.columns = [
    "Feature",
    "Value"
]

detail_df["Value"] = detail_df["Value"].astype(str)

st.dataframe(
    detail_df,
    width="stretch"
)
# -------------------------
# Risk Drivers
# -------------------------

st.subheader("Risk Drivers")

drivers = []

if selected_row["api_change_pct"] < -40:
    drivers.append("Usage dropped significantly")

if selected_row["critical_tickets"] >= 3:
    drivers.append("Multiple critical support tickets")

if selected_row["open_tickets"] >= 3:
    drivers.append("Several unresolved tickets")

if selected_row["nps_risk"] == 3:
    drivers.append("Low NPS score")
    
if selected_row.get("competitor_mentioned", 0) == 1:
    drivers.append("Competitor evaluation detected")

if selected_row.get("renewal_concern", 0) == 1:
    drivers.append("Renewal concern mentioned by CSM")

if selected_row.get("executive_involved", 0) == 1:
    drivers.append("Executive stakeholder escalation")

if selected_row.get("budget_issue", 0) == 1:
    drivers.append("Budget pressure identified")

if selected_row.get("product_complaint", 0) == 1:
    drivers.append("Product dissatisfaction reported")

for d in drivers:
    st.warning(d)

# -------------------------
# AI Risk Explanation
# -------------------------

st.subheader("AI Risk Explanation")

explanation = generate_explanation(
    selected_row
)

st.info(explanation)