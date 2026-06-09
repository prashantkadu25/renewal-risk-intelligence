import re

def split_notes(notes_text):

    sections = re.split(
        r"\n---\n",
        notes_text
    )

    cleaned = []

    for section in sections:

        section = section.strip()

        if (
            len(section) > 20
            and "CSM Call Notes" not in section
        ):
            cleaned.append(section)

    return cleaned