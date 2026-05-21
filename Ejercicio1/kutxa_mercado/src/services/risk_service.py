import random

class RiskService:
    """
    Servicio encargado de la salud del modelo predictivo (MLOps).
    """
    def __init__(self, volatilidad_entrenamiento: float = 0.15):
        # Baseline con el que se entrenó el modelo originalmente
        self.vol_base = volatilidad_entrenamiento

    def get_score(self, ticker: str) -> float:
        """
        COMANDO SCORE: Predice la probabilidad de caída del activo (0-1).
        """
        # Simulación de inferencia de IA
        return round(random.uniform(0.1, 0.9), 2)

    def check_drift(self, volatilidad_actual: float) -> bool:
        """
        COMANDO DRIFT: Compara la realidad actual con el entrenamiento.
        Retorna True si hay una desviación peligrosa.
        """
        desviacion = abs(volatilidad_actual - self.vol_base)
        # Si la volatilidad ha cambiado más de un 10%, el modelo "alucina"
        return desviacion > 0.10