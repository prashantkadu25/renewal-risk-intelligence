import json
import re
import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_note(note_text):

    prompt = f"""
You are a Customer Success Risk Analyst.

Analyze the customer note.

Return ONLY valid JSON.

{{
  "account_name":"",
  "competitor_mentioned":false,
  "budget_issue":false,
  "executive_involved":false,
  "renewal_concern":false,
  "product_complaint":false,
  "security_concern":false,
  "expansion_opportunity":false,
  "downgrade_risk":false,
  "summary":""
}}

Customer Note:

{note_text}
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

    result = response.choices[0].message.content

    # remove markdown wrappers
    result = re.sub(r"```json", "", result)
    result = re.sub(r"```", "", result)

    result = result.strip()

    try:

        parsed = json.loads(result)

        return parsed

    except Exception as e:

        print("JSON Parse Error:", e)
        print(result)

        return {
            "account_name": "",
            "competitor_mentioned": False,
            "budget_issue": False,
            "executive_involved": False,
            "renewal_concern": False,
            "product_complaint": False,
            "security_concern": False,
            "expansion_opportunity": False,
            "downgrade_risk": False,
            "summary": ""
        }