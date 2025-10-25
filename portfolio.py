from typing import Dict, List, Optional
from dataclasses import dataclass
from stock import Stock


@dataclass
class RebalanceAction:
    """Info sobre una operación de rebalanceo."""
    symbol: str
    action: str
    quantity: float
    value: float
    current_allocation: float
    target_allocation: float
    
    def __repr__(self) -> str:
        return (f"{self.action} {self.quantity:.4f} acciones de {self.symbol} "
                f"(${self.value:.2f}) - Actual: {self.current_allocation:.2f}% -> "
                f"Objetivo: {self.target_allocation:.2f}%")


class Portfolio:
    """Gestiona un portafolio de acciones con rebalanceo automático."""
    
    def __init__(self, target_allocation: Optional[Dict[str, float]] = None):
        self._stocks: Dict[str, Stock] = {}
        self._target_allocation: Dict[str, float] = target_allocation or {}
        
        # Validar que sume 100%
        if self._target_allocation:
            total = sum(self._target_allocation.values())
            if not (0.99 <= total <= 1.01):
                raise ValueError(f"La asignación debe sumar 1.0, actual: {total}")
    
    def add_stock(self, stock: Stock) -> None:
        if stock.symbol in self._stocks:
            self._stocks[stock.symbol].quantity += stock.quantity
        else:
            self._stocks[stock.symbol] = stock
    
    def remove_stock(self, symbol: str) -> None:
        if symbol in self._stocks:
            del self._stocks[symbol]
    
    def get_stock(self, symbol: str) -> Optional[Stock]:
        return self._stocks.get(symbol)
    
    def get_total_value(self) -> float:
        return sum(stock.get_value() for stock in self._stocks.values())
    
    def get_current_allocation(self) -> Dict[str, float]:
        """Retorna la distribución actual en porcentajes."""
        total_value = self.get_total_value()
        
        if total_value == 0:
            return {symbol: 0.0 for symbol in self._stocks.keys()}
        
        return {
            symbol: stock.get_value() / total_value
            for symbol, stock in self._stocks.items()
        }
    
    def set_target_allocation(self, allocation: Dict[str, float]) -> None:
        total = sum(allocation.values())
        if not (0.99 <= total <= 1.01):
            raise ValueError(f"Debe sumar 1.0, actual: {total}")
        
        self._target_allocation = allocation
    
    def rebalance(self, tolerance: float = 0.01) -> List[RebalanceAction]:
        """
        Calcula qué comprar/vender para alcanzar la asignación objetivo.
        tolerance: porcentaje mínimo de diferencia para rebalancear (default 1%)
        """
        if not self._target_allocation:
            raise ValueError("No hay asignación objetivo definida")
        
        actions: List[RebalanceAction] = []
        total_value = self.get_total_value()
        
        if total_value == 0:
            raise ValueError("El portafolio está vacío")
        
        current_allocation = self.get_current_allocation()
        
        for symbol, target_pct in self._target_allocation.items():
            target_value = total_value * target_pct
            current_value = self._stocks.get(symbol).get_value() if symbol in self._stocks else 0.0
            current_pct = current_allocation.get(symbol, 0.0)
            difference_pct = target_pct - current_pct
            
            if abs(difference_pct) <= tolerance:
                continue
            
            difference_value = target_value - current_value
            
            if symbol in self._stocks:
                price = self._stocks[symbol].get_current_price()
            else:
                raise ValueError(f"No hay info de precio para {symbol}")
            
            quantity = abs(difference_value) / price
            action_type = "COMPRAR" if difference_value > 0 else "VENDER"
            
            action = RebalanceAction(
                symbol=symbol,
                action=action_type,
                quantity=quantity,
                value=abs(difference_value),
                current_allocation=current_pct * 100,
                target_allocation=target_pct * 100
            )
            actions.append(action)
        
        # Vender acciones que ya no queremos
        for symbol in self._stocks.keys():
            if symbol not in self._target_allocation:
                stock = self._stocks[symbol]
                if stock.quantity > 0:
                    value = stock.get_value()
                    current_pct = current_allocation.get(symbol, 0.0)
                    
                    action = RebalanceAction(
                        symbol=symbol,
                        action="VENDER",
                        quantity=stock.quantity,
                        value=value,
                        current_allocation=current_pct * 100,
                        target_allocation=0.0
                    )
                    actions.append(action)
        
        return actions
    
    def get_stocks(self) -> Dict[str, Stock]:
        return self._stocks.copy()
    
    def __repr__(self) -> str:
        total_value = self.get_total_value()
        allocation = self.get_current_allocation()
        
        lines = [f"Portfolio (Valor Total: ${total_value:.2f})"]
        lines.append("-" * 60)
        
        for symbol, stock in self._stocks.items():
            pct = allocation.get(symbol, 0.0) * 100
            value = stock.get_value()
            lines.append(f"  {symbol}: {stock.quantity:.4f} acciones @ ${stock.get_current_price():.2f} = ${value:.2f} ({pct:.2f}%)")
        
        return "\n".join(lines)

