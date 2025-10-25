# Sistema de Portafolio con Rebalanceo

Sistema para gestionar un portafolio de inversiones y calcular qué acciones comprar/vender para mantener una distribución objetivo.

## Qué hace

- Gestiona acciones con sus cantidades y precios
- Define una asignación objetivo (ej: 40% META, 60% AAPL)
- Calcula automáticamente qué operar para mantener el balance

## Estructura

```
stock.py        → Clase Stock y abstracción PriceProvider
portfolio.py    → Clase Portfolio con lógica de rebalanceo
main.py         → Ejemplo de uso
```

## Uso

```python
# Proveedor de precios
provider = SimplePriceProvider({"META": 350.00, "AAPL": 175.00})

# Crear portafolio con objetivo 50/50
portfolio = Portfolio({"META": 0.50, "AAPL": 0.50})

# Agregar acciones
portfolio.add_stock(Stock("META", 10, provider))
portfolio.add_stock(Stock("AAPL", 5, provider))

# Calcular rebalanceo
actions = portfolio.rebalance()
for action in actions:
    print(action)
```


## Algoritmo de Rebalanceo

Para cada acción:
1. Calcula valor objetivo: `total × porcentaje_objetivo`
2. Compara con valor actual
3. Si la diferencia > tolerancia:
   - Si falta → COMPRAR
   - Si sobra → VENDER
4. Calcula cantidad: `diferencia / precio`

Ejemplo:
- Total portafolio: $10,000
- Objetivo META: 40% → debería tener $4,000
- Actual META: $2,800
- Diferencia: $1,200
- Precio META: $350
- **Acción: COMPRAR 3.43 acciones** ($1,200 / $350)

## Ejecutar

```bash
python main.py
```

