"""Módulo de cálculo de facturación de pedidos (HU-06)."""

IMPUESTO_POR_DEFECTO = 19.0
IMPUESTO_MINIMO = 0.0
IMPUESTO_MAXIMO = 100.0
DECIMALES_MONEDA = 2


def _validar_y_calcular_linea(item: dict[str, float | int]) -> float:
    """Valida los campos de una línea de pedido y retorna su subtotal."""
    precio = item.get("precio_unitario", 0)
    cantidad = item.get("cantidad", 0)

    if isinstance(precio, bool) or not isinstance(precio, (int, float)) or precio <= 0:
        raise ValueError("El precio unitario debe ser mayor a cero")
    if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
        raise ValueError("La cantidad del producto debe ser un entero mayor a cero")

    return float(precio) * cantidad


def calcular_total_pedido(
    items: list[dict[str, float | int]],
    porcentaje_impuesto: float = IMPUESTO_POR_DEFECTO,
) -> dict[str, float]:
    """Calcula subtotal, impuesto y total de un pedido según el contrato de HU-06."""
    if not items:
        raise ValueError("Debe agregar al menos un producto al pedido")
    if (
        isinstance(porcentaje_impuesto, bool)
        or not isinstance(porcentaje_impuesto, (int, float))
        or not (IMPUESTO_MINIMO <= porcentaje_impuesto <= IMPUESTO_MAXIMO)
    ):
        raise ValueError("El porcentaje de impuesto debe estar entre 0 y 100")

    subtotal = round(sum(_validar_y_calcular_linea(item) for item in items), DECIMALES_MONEDA)
    impuesto = round(subtotal * (porcentaje_impuesto / IMPUESTO_MAXIMO), DECIMALES_MONEDA)
    total = round(subtotal + impuesto, DECIMALES_MONEDA)

    return {
        "subtotal": subtotal,
        "impuesto": impuesto,
        "total": total,
    }
