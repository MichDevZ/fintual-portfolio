from stock import Stock, PriceProvider
from portfolio import Portfolio


class SimplePriceProvider(PriceProvider):
    """Proveedor hardcodeado para testing."""
    
    def __init__(self, prices: dict):
        self._prices = prices
    
    def get_current_price(self, symbol: str) -> float:
        if symbol not in self._prices:
            raise KeyError(f"No hay precio para {symbol}")
        return self._prices[symbol]


def main():
    print("=" * 70)
    print("Sistema de Gestion de Portafolio")
    print("=" * 70)
    print()
    
    # Setup
    provider = SimplePriceProvider({
        "META": 350.00,
        "AAPL": 175.00,
        "GOOGL": 140.00,
        "MSFT": 380.00
    })
    
    print("Precios: META=$350, AAPL=$175, GOOGL=$140, MSFT=$380\n")
    
    # Objetivo: como quiero que este distribuido mi dinero
    target = {
        "META": 0.40,
        "AAPL": 0.30,
        "GOOGL": 0.20,
        "MSFT": 0.10
    }
    
    portfolio = Portfolio(target_allocation=target)
    
    # Agrego acciones (cantidades desbalanceadas)
    portfolio.add_stock(Stock("META", 5.0, provider))
    portfolio.add_stock(Stock("AAPL", 15.0, provider))
    portfolio.add_stock(Stock("GOOGL", 8.0, provider))
    portfolio.add_stock(Stock("MSFT", 2.0, provider))
    
    print("Portafolio actual:")
    print(portfolio)
    print()
    
    # Ver diferencias
    print("Analisis:")
    print("-" * 70)
    curr = portfolio.get_current_allocation()
    total = portfolio.get_total_value()
    
    print(f"Total: ${total:,.2f}\n")
    print(f"{'Stock':<10} {'Actual':<12} {'Target':<12} {'Diff':<12}")
    print("-" * 50)
    
    for symbol in target.keys():
        c = curr.get(symbol, 0.0) * 100
        t = target[symbol] * 100
        d = c - t
        mark = " (!)" if abs(d) > 5 else ""
        print(f"{symbol:<10} {c:>10.2f}%  {t:>10.2f}%  {d:>+10.2f}%{mark}")
    
    print("\n" + "=" * 70)
    print("Rebalanceo necesario:")
    print("=" * 70 + "\n")
    
    actions = portfolio.rebalance(tolerance=0.01)
    
    if not actions:
        print("Ya esta balanceado")
    else:
        for i, action in enumerate(actions, 1):
            print(f"{i}. {action}")
        
        print()
        buy = sum(a.value for a in actions if a.action == "COMPRAR")
        sell = sum(a.value for a in actions if a.action == "VENDER")
        
        print(f"Total vender: ${sell:,.2f}")
        print(f"Total comprar: ${buy:,.2f}")
        print(f"Diferencia: ${buy - sell:,.2f}")
    
    print("\n" + "=" * 70)
    print("Ejemplo 2: Eliminar accion que no quiero")
    print("=" * 70 + "\n")
    
    # Quiero solo META y AAPL 50/50
    p2 = Portfolio({"META": 0.50, "AAPL": 0.50})
    p2.add_stock(Stock("META", 10.0, provider))
    p2.add_stock(Stock("AAPL", 20.0, provider))
    p2.add_stock(Stock("GOOGL", 5.0, provider))  # Esta no la quiero
    
    print(p2)
    print("\nQue hacer:")
    for i, a in enumerate(p2.rebalance(), 1):
        print(f"{i}. {a}")
    
    print()


if __name__ == "__main__":
    main()
