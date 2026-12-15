from src.api_client import get_currency_rates
from src.filters import extract_phone_transfers
from src.loader import create_sample_data, load_transactions
from src.reporter import calculate_weekday_weekend_stats, export_full_report


def main() -> None:
    input_file = "data/transactions.xlsx"
    output_file = "data/analytics_report.xlsx"

    print("1. Генерация и загрузка выписки...")
    create_sample_data(input_file)
    df = load_transactions(input_file)

    print("2. Поиск переводов физлицам...")
    transfers = extract_phone_transfers(df)

    print("3. Получение курсов валют...")
    rates = get_currency_rates(("USD", "EUR"))

    print("4. Расчет статистики и формирование отчета...")
    stats = calculate_weekday_weekend_stats(df)
    export_full_report(output_file, stats, transfers, rates)

    print(f"Готово! Отчет сохранен в {output_file}")


if __name__ == "__main__":
    main()
