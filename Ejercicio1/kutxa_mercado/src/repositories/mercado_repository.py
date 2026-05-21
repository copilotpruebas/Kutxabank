from typing import Dict

class MercadoRepository:
    """Simula una conexión con un terminal de Bloomberg o Reuters."""
    
    def __init__(self):
        # Precios de cierre actuales
        self._precios = {
            "SAN.MC": 4.15,
            "AAPL": 182.30,
            "GBONDS": 985.0
        }

    def obtener_precios_tiempo_real(self) -> Dict[str, float]:
        return self._precios