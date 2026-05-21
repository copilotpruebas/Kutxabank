def fmt_currency(value: float) -> str:
    return f"{value:,.2f} €"

def fmt_pct(value: float) -> str:
    return f"{value * 100:.2f} %"