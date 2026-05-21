from dataclasses import dataclass

@dataclass
class MarketData:
    ticker: str
    precio_actual: float
    volatilidad: float  # Dato necesario para el Drift