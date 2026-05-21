from dataclasses import dataclass

@dataclass
class Activo:
    isin: str
    nombre: str
    cantidad: float
    ticker: str  # Enlace con el módulo de mercado
    tipo: str    # 'RV' (Renta Variable), 'RF' (Renta Fija)
    precio_compra: float

    def __post_init__(self):
        if self.cantidad <= 0:
            raise ValueError(f"La cantidad de {self.isin} debe ser mayor que cero.")