from typing import List, Dict

class MarketAnalisisService:
    """Servicio de análisis de exposición y riesgo de mercado."""

    def calcular_exposicion_por_tipo(self, activos: List, valor_total: float) -> Dict:
        """Analiza cuánto peso tiene la Renta Variable frente a la Renta Fija."""
        exposicion = {"RV": 0.0, "RF": 0.0}
        
        if valor_total == 0: return exposicion

        for a in activos:
            # Nota: Necesitaríamos el precio aquí también, o pasarlo ya calculado
            # Para este ejemplo, simplificamos el peso relativo
            exposicion[a.tipo] += 1  # Lógica simplificada para el ejemplo

        return exposicion