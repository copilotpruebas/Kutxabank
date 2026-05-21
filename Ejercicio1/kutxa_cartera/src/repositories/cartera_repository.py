from ..models.activo import Activo
from typing import List

class CarteraRepository:
    def __init__(self):
        # Datos de la cartera del cliente (Simulados)
        self._posiciones = [
            {"isin": "ES0113900J37", "nombre": "Santander", "cantidad": 1000.0, "ticker": "SAN.MC", "tipo": "RV", "precio_compra": 3.20},
            {"isin": "US0378331005", "nombre": "Apple Inc", "cantidad": 50.0, "ticker": "AAPL", "tipo": "RV", "precio_compra": 150.0},
            {"isin": "ES0000012B62", "nombre": "Bonos Estado", "cantidad": 20.0, "ticker": "GBONDS", "tipo": "RF", "precio_compra": 1005.0}
        ]

    def obtener_posiciones(self) -> List[Activo]:
        return [Activo(**p) for p in self._posiciones]