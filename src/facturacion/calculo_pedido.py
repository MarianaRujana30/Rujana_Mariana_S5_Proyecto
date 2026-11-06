"""Módulo de cálculo de facturación de pedidos (HU-06)."""


def calcular_total_pedido(
    items: list[dict[str, float | int]],
    porcentaje_impuesto: float = 19.0,
) -> dict[str, float]:
    """Calcula subtotal, impuesto y total de un pedido."""
    if not items:
        raise ValueError("Debe agregar al menos un producto al pedido")
    if porcentaje_impuesto < 0.0 or porcentaje_impuesto > 100.0:
        raise ValueError("El porcentaje de impuesto debe estar entre 0 y 100")

    subtotal_acumulado = 0.0
    for item in items:
        precio = item.get("precio_unitario", 0)
        cantidad = item.get("cantidad", 0)
        if precio <= 0:
            raise ValueError("El precio unitario debe ser mayor a cero")
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad del producto debe ser un entero mayor a cero")
        subtotal_acumulado += precio * cantidad

    subtotal = round(float(subtotal_acumulado), 2)
    impuesto = round(subtotal * (porcentaje_impuesto / 100.0), 2)
    total = round(subtotal + impuesto, 2)
    return {
        "subtotal": subtotal,
        "impuesto": impuesto,
        "total": total,
    }
