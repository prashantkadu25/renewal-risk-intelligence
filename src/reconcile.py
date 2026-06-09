from rapidfuzz import process
from rapidfuzz import fuzz


def find_account_match(note_account_name, account_names):

    match = process.extractOne(
        note_account_name,
        account_names,
        scorer=fuzz.token_sort_ratio
    )

    if match:

        matched_name = match[0]
        score = match[1]

        return matched_name, score

    return None, 0