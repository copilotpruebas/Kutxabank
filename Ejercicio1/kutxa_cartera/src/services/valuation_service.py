from typing import List, Dict

class ValuationService:
    def calcular_valoracion_y_pnl(self, activos: List, precios_actuales: Dict) -> Dict:
        """Calcula el valor de mercado y la plusvalía/minusvalía (PnL)."""
        patrimonio_total = 0.0
        pnl_total = 0.0
        detalle = []

        for a in activos:
            precio_mercado = precios_actuales.get(a.ticker, 0.0)
            valor_mercado = a.cantidad * precio_mercado
            valor_coste = a.cantidad * a.precio_compra
            
            pnl_latente = valor_mercado - valor_coste
            patrimonio_total += valor_mercado
            pnl_total += pnl_latente

            detalle.append({
                "ticker": a.ticker,
                "valor_mercado": valor_mercado,
                "pnl": pnl_latente
            })

        return {
            "patrimonio_total": patrimonio_total,
            "pnl_consolidado": pnl_total,
            "activos": detalle
        }