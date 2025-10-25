from abc import ABC, abstractmethod


class PriceProvider(ABC):
    """Interfaz para obtener precios de acciones."""
    
    @abstractmethod
    def get_current_price(self, symbol: str) -> float:
        """Retorna el precio actual de una acción."""
        pass


class Stock:
    """Representa una acción con su símbolo, cantidad y precio."""
    
    def __init__(self, symbol: str, quantity: float, price_provider: PriceProvider):
        if quantity < 0:
            raise ValueError("La cantidad no puede ser negativa")
        
        self._symbol = symbol
        self._quantity = quantity
        self._price_provider = price_provider
    
    @property
    def symbol(self) -> str:
        return self._symbol
    
    @property
    def quantity(self) -> float:
        return self._quantity
    
    @quantity.setter
    def quantity(self, value: float):
        if value < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self._quantity = value
    
    def get_current_price(self) -> float:
        return self._price_provider.get_current_price(self._symbol)
    
    def get_value(self) -> float:
        """Retorna el valor total: cantidad * precio."""
        return self._quantity * self.get_current_price()
    
    def __repr__(self) -> str:
        return f"Stock('{self._symbol}', qty={self._quantity}, price=${self.get_current_price():.2f})"

