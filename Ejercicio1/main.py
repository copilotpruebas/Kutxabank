from kutxa_cartera.src.repositories.cartera_repository import CarteraRepository
from kutxa_cartera.src.services.valuation_service import ValuationService
from kutxa_mercado.src.repositories.mercado_repository import MercadoRepository
from kutxa_cartera.src.utils.formatters import fmt_currency

def main():
    print("=== KUTXABANK INVESTMENT: TERMINAL DE POSICIONES ===\n")

    # 1. Inicializar Capas
    repo_cartera = CarteraRepository()
    repo_mercado = MercadoRepository()
    serv_val = ValuationService()

    # 2. Cargar Datos
    mis_activos = repo_cartera.obtener_posiciones()
    precios_hoy = repo_mercado.obtener_precios_tiempo_real()

    # 3. Ejecutar Lógica Financiera
    reporte = serv_val.calcular_valoracion_y_pnl(mis_activos, precios_hoy)

    # 4. Mostrar Informe
    print(f"RESUMEN DE CARTERA")
    print(f"Patrimonio Total: {fmt_currency(reporte['patrimonio_total'])}")
    
    pnl = reporte['pnl_consolidado']
    estado_pnl = "🟢" if pnl >= 0 else "🔴"
    print(f"PnL Consolidado:  {estado_pnl} {fmt_currency(pnl)}")
    
    print("\nDETALLE POR POSICIÓN:")
    print(f"{'Ticker':<10} | {'Valor Mercado':<15} | {'PnL Latente':<15}")
    print("-" * 45)
    
    for item in reporte['activos']:
        print(f"{item['ticker']:<10} | {fmt_currency(item['valor_mercado']):<15} | {fmt_currency(item['pnl']):<15}")

    print("\n--- Documento para uso interno. Cumplimiento MiFID II ---")

if __name__ == "__main__":
    main()