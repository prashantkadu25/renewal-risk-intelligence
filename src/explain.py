from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_explanation(row):

    prompt = f"""
You are a BizOps Renewal Analyst.

Account: {row['account_name']}

Risk Score: {row['risk_score']}
Risk Tier: {row['risk_tier']}

Usage Change: {row.get('api_change_pct', 0)}
User Change: {row.get('user_change_pct', 0)}

Critical Tickets: {row.get('critical_tickets', 0)}
Open Tickets: {row.get('open_tickets', 0)}

Competitor Mentioned: {row.get('competitor_mentioned', 0)}
Budget Issue: {row.get('budget_issue', 0)}
Executive Involved: {row.get('executive_involved', 0)}
Renewal Concern: {row.get('renewal_concern', 0)}
Product Complaint: {row.get('product_complaint', 0)}

CSM Summary:
{row.get('summary', '')}

Generate:

1. Risk Summary
2. Main Drivers
3. Recommended Action

Maximum 120 words.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content