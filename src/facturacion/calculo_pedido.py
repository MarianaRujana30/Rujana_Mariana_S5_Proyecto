"""Módulo de cálculo de facturación de pedidos (HU-06)."""


def calcular_total_pedido(
    items: list[dict[str, float | int]],
    porcentaje_impuesto: float = 19.0,
) -> dict[str, float]:
    """Calcula subtotal, impuesto y total de un pedido."""
    raise NotImplementedError("Pendiente de implementación (pruebas en rojo)")
