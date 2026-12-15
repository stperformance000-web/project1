from typing import Dict
import requests


CBR_API_URL = "https://cbr-xml-daily.ru"


def get_currency_rates(currencies: tuple[str, ...] = ("USD", "EUR")) -> Dict[str, float]:
    """Получает актуальные курсы валют к рублю через API."""
    try:
        response = requests.get(CBR_API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()
        rates = {}
        for curr in currencies:
            if curr in data.get("Valute", {}):
                rates[curr] = float(data["Valute"][curr]["Value"])
        return rates
    except requests.RequestException as e:
        print(f"Ошибка при запросе к API валют: {e}")
        return {"USD": 95.0, "EUR": 102.0}
