from datetime import date
import os


def validate_title(title: str) -> str:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Titre obligatoire")
    return cleaned


def is_overdue(due: date) -> bool:
    return due < date.today()
