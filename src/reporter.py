from typing import Dict
import pandas as pd


def calculate_weekday_weekend_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Считает средние траты в будни и выходные дни."""
    expenses = df[df["Сумма операции"] < 0].copy()
    expenses["Сумма расхода"] = expenses["Сумма операции"].abs()
    expenses["Тип дня"] = expenses["Дата операции"].dt.day_of_week.apply(
        lambda day: "Выходной" if day >= 5 else "Будний день"
    )

    stats = expenses.groupby("Тип дня", as_index=False)["Сумма расхода"].agg(
        Средний_чек="mean",
        Всего_потрачено="sum",
        Количество_операций="count"
    )
    return pd.DataFrame(stats).round(2)


def export_full_report(
    output_path: str,
    stats_df: pd.DataFrame,
    transfers_df: pd.DataFrame,
    rates: Dict[str, float]
) -> None:
    """Сохраняет многостраничный аналитический отчет в Excel."""
    rates_df = pd.DataFrame(list(rates.items()), columns=["Валюта", "Курс к RUB"])

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        stats_df.to_excel(writer, sheet_name="Статистика трат", index=False)
        transfers_df.to_excel(writer, sheet_name="Переводы по СБП", index=False)
        rates_df.to_excel(writer, sheet_name="Курсы валют", index=False)
