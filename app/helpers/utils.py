def format_currency(amount: float, currency_symbol: str = "$") -> str:
    return f"{currency_symbol}{amount:.2f}"
