import pandas as pd
from src.filters import extract_phone_transfers
from src.reporter import calculate_weekday_weekend_stats


def test_extract_phone_transfers() -> None:
    df = pd.DataFrame({
        "Категория": ["Переводы", "Еда"],
        "Описание": ["Перевод +7 999 111-22-33", "Магазин"],
        "Сумма операции": [-1000.0, -500.0]
    })
    res = extract_phone_transfers(df)
    assert len(res) == 1
    assert res.iloc[0]["Найденный телефон"] == "+7 999 111-22-33"


def test_calculate_stats() -> None:
    df = pd.DataFrame({
        "Дата операции": pd.to_datetime(["2026-12-01", "2026-12-06"]),  # Вторник и Воскресенье
        "Сумма операции": [-1000.0, -2000.0]
    })
    stats = calculate_weekday_weekend_stats(df)
    assert len(stats) == 2
