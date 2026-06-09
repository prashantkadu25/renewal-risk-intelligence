# Renewal Risk Intelligence Engine

## Overview

This project is a prototype Renewal Risk Intelligence System built for Contentstack's BizOps team.

The objective is to proactively identify accounts that are likely to churn or downgrade within the next 90 days and provide actionable insights before renewal conversations occur.

The solution combines structured business signals, unstructured customer feedback, and LLM-powered analysis to generate risk scores, risk tiers, and account-level explanations.

---

## Business Problem

Renewal risk is often identified too late through manual reviews, Salesforce notes, and ad-hoc communication.

This solution helps BizOps teams:

* Identify at-risk accounts early
* Prioritize renewal outreach
* Understand key churn drivers
* Surface hidden risks such as silent churn
* Generate actionable recommendations

---

## Data Sources

The solution integrates six different data sources:

### 1. accounts.csv

* Account details
* ARR
* Industry
* Plan tier
* Contract renewal dates

### 2. usage_metrics.csv

* Monthly API calls
* Active users
* Workflow usage
* SDK versions

### 3. support_tickets.csv

* Ticket volume
* Severity levels
* Resolution times
* Open ticket counts

### 4. nps_responses.csv

* Customer satisfaction scores
* Verbatim customer feedback

### 5. csm_notes.txt

* Unstructured customer success notes
* Competitor mentions
* Budget concerns
* Executive escalations
* Renewal hesitation

### 6. changelog.md

* Product updates
* SDK deprecations
* Migration-related changes

---

## Solution Architecture

Data Sources
↓
Data Ingestion
↓
Data Cleaning & Reconciliation
↓
Feature Engineering
↓
LLM-Based Signal Extraction
↓
Risk Scoring Engine
↓
Risk Tier Classification
↓
Dashboard & Recommendations

---

## Entity Resolution

Customer names within CSM notes are inconsistent.

Examples:

* BritePath Solutions → BrightPath Solutions
* Pinacle Media → Pinnacle Media Group
* Acme Corporation → Acme Corp

Fuzzy matching using RapidFuzz was implemented to reconcile account references.

---

## Feature Engineering

### Usage Signals

Generated features:

* API usage change %
* Active user change %
* Workflow usage change %
* SDK risk indicator

### Support Signals

Generated features:

* Total tickets
* Critical tickets
* Average resolution time
* Open tickets

### NPS Signals

Generated features:

* NPS score
* NPS risk category

### CSM Signals (LLM Extracted)

Extracted using Groq Llama 3.3 70B:

* Competitor mentions
* Budget issues
* Executive involvement
* Renewal concerns
* Product complaints
* Security concerns
* Downgrade risk

---

## LLM Integration

Model Used:

Groq Llama 3.3 70B Versatile

The LLM converts unstructured CSM notes into structured business signals.

Example:

Input:

"Customer evaluating Hygraph. CTO involved. Budget cuts announced."

Output:

* Competitor Mention = True
* Executive Involvement = True
* Budget Issue = True

This allows unstructured business context to become part of the risk scoring process.

---

## Risk Scoring Framework

Risk scores are calculated using weighted business signals.

Examples:

### Usage Decline

* Significant API drop
* User decline
* Workflow decline

### Customer Support Risk

* Multiple critical tickets
* Large number of unresolved issues

### Customer Sentiment

* Low NPS
* Product complaints

### Renewal Risk

* Competitor evaluation
* Executive escalation
* Budget constraints
* Explicit renewal concerns

Scores are normalized between 0 and 100.

Risk tiers:

* High Risk → 70+
* Medium Risk → 40–69
* Low Risk → Below 40

---

## Non-Obvious Insight

### Silent Churn Detection

Traditional dashboards often focus on NPS.

However, some customers report positive sentiment while product usage steadily declines.

A custom Silent Churn signal was created:

* Healthy NPS
* Significant usage decline

These accounts may appear healthy but are at risk during renewal.

This insight would be difficult to identify using simple rule-based systems.

---

## Dashboard Features

The Streamlit dashboard provides:

* Accounts renewing within 90 days
* Risk distribution
* Top renewal risks
* Account-level drill-down
* Risk drivers
* AI-generated explanations

---

## Output

Generated report:

outputs/final_risk_report.csv

Contains:

* Account information
* Risk score
* Risk tier
* Engineered features
* Renewal intelligence indicators

---

## Installation

### Clone Repository

```bash
git clone <repository_url>
cd renewal-risk-intelligence
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment

Create .env file:

```env
GROQ_API_KEY=your_api_key
```

### Run Dashboard

```bash
streamlit run app.py
```

---

## Future Improvements

* Historical model training using actual renewal outcomes
* Feature store for LLM outputs
* Automated retraining pipeline
* Real-time CRM integration
* Churn probability prediction using ML models
* Multi-language sentiment analysis
* Vector database for customer interaction history

---

## Tech Stack

* Python
* Pandas
* Streamlit
* Groq LLM
* RapidFuzz
* NumPy

---

## Author

Prashant Kadu

Applied AI / Machine Learning Engineer
