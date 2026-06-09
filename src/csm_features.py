import pandas as pd
from tqdm import tqdm

from src.note_parser import split_notes
from src.llm_processor import analyze_note
from src.reconcile import find_account_match


def build_csm_features(notes_text, accounts):

    account_names = accounts["account_name"].tolist()

    note_chunks = split_notes(notes_text)

    rows = []

    for note in tqdm(note_chunks):

        result = analyze_note(note)

        account_name = result.get(
            "account_name",
            ""
        )

        matched_name, score = find_account_match(
            account_name,
            account_names
        )
        if score < 80:
            continue

        account_row = accounts[
            accounts["account_name"]
            == matched_name
        ]

        if len(account_row) == 0:
            continue

        account_id = (
            account_row["account_id"]
            .iloc[0]
        )

        rows.append({

            "account_id": account_id,

            "competitor_mentioned":
                int(result.get(
                    "competitor_mentioned",
                    False
                )),

            "budget_issue":
                int(result.get(
                    "budget_issue",
                    False
                )),

            "executive_involved":
                int(result.get(
                    "executive_involved",
                    False
                )),

            "renewal_concern":
                int(result.get(
                    "renewal_concern",
                    False
                )),

            "product_complaint":
                int(result.get(
                    "product_complaint",
                    False
                )),

            "security_concern":
                int(result.get(
                    "security_concern",
                    False
                )),

            "expansion_opportunity":
                int(result.get(
                    "expansion_opportunity",
                    False
                )),

            "downgrade_risk":
                int(result.get(
                    "downgrade_risk",
                    False
                )),

            "summary":
                result.get(
                    "summary",
                    ""
                )

        })

    return pd.DataFrame(rows)