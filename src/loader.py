import os
from pathlib import Path
import pandas as pd


def create_sample_data(filepath: str = "data/transactions.xlsx") -> None:
    """Создает тестовую банковскую выписку, если файла еще нет."""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    if os.path.exists(filepath):
        return

    data = [
        {
            "Дата операции": "2026-12-01 10:15:00",
            "Сумма операции": -1500.0,
            "Категория": "Переводы",
            "Описание": "Перевод по СБП +7 999 123-45-67 Иван И.",
        },
        {
            "Дата операции": "2026-12-02 14:20:00",
            "Сумма операции": -3200.5,
            "Категория": "Супермаркеты",
            "Описание": "Пятерочка",
        },
        {
            "Дата операции": "2026-12-05 18:00:00",
            "Сумма операции": -5000.0,
            "Категория": "Переводы",
            "Описание": "Перевод на карту 89123456789 Анна С.",
        },
        {
            "Дата операции": "2026-12-06 12:30:00",
            "Сумма операции": -4500.0,
            "Категория": "Рестораны",
            "Описание": "Кафе Уют",
        },
        {
            "Дата операции": "2026-12-07 16:45:00",
            "Сумма операции": -2100.0,
            "Категория": "Транспорт",
            "Описание": "Яндекс Такси",
        },
        {
            "Дата операции": "2026-12-08 09:10:00",
            "Сумма операции": 85000.0,
            "Категория": "Пополнения",
            "Описание": "Зарплата",
        },
    ]
    df = pd.DataFrame(data)
    df.to_excel(filepath, index=False)


def load_transactions(filepath: str) -> pd.DataFrame:
    """Загружает транзакции из Excel или CSV файла."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Файл не найден: {filepath}")

    if filepath.endswith(".xlsx"):
        df = pd.read_excel(filepath)
    elif filepath.endswith(".csv"):
        df = pd.read_csv(filepath)
    else:
        raise ValueError("Поддерживаются только форматы .xlsx и .csv")

    df["Дата операции"] = pd.to_datetime(df["Дата операции"])
    return df.dropna(subset=["Дата операции", "Сумма операции"])
