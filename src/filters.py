import re
import pandas as pd


PHONE_PATTERN = re.compile(r"(?:\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}")


def extract_phone_transfers(df: pd.DataFrame) -> pd.DataFrame:
    """Фильтрует переводы физлицам с номерами телефонов через RegEx."""
    is_transfer = df["Категория"].str.contains("Переводы", case=False, na=False)
    has_phone = df["Описание"].astype(str).apply(lambda text: bool(PHONE_PATTERN.search(text)))

    result = df[is_transfer & has_phone].copy()
    result["Найденный телефон"] = result["Описание"].apply(
        lambda text: match.group(0) if (match := PHONE_PATTERN.search(str(text))) else None
    )
    return result
