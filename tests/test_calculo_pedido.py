"""Pruebas unitarias para calcular_total_pedido (HU-06)."""

import unittest
from src.facturacion.calculo_pedido import calcular_total_pedido


class TestCalcularTotalPedido(unittest.TestCase):
    """Suite de pruebas: 2 normales, 3 de límite y 3 de error."""

    def test_calcula_total_escenario_hu06_con_impuesto_19(self) -> None:
        items = [
            {"precio_unitario": 18000, "cantidad": 2},
            {"precio_unitario": 7000, "cantidad": 1},
        ]
        resultado = calcular_total_pedido(items, porcentaje_impuesto=19.0)
        self.assertEqual(
            resultado,
            {"subtotal": 43000.0, "impuesto": 8170.0, "total": 51170.0},
        )

    def test_calcula_total_varios_productos_con_impoconsumo_8(self) -> None:
        items = [
            {"precio_unitario": 14000, "cantidad": 3},
            {"precio_unitario": 4500, "cantidad": 2},
        ]
        resultado = calcular_total_pedido(items, porcentaje_impuesto=8.0)
        self.assertEqual(
            resultado,
            {"subtotal": 51000.0, "impuesto": 4080.0, "total": 55080.0},
        )

    def test_limite_impuesto_cero_exento(self) -> None:
        items = [{"precio_unitario": 15000, "cantidad": 1}]
        resultado = calcular_total_pedido(items, porcentaje_impuesto=0.0)
        self.assertEqual(
            resultado,
            {"subtotal": 15000.0, "impuesto": 0.0, "total": 15000.0},
        )

    def test_limite_impuesto_cien_por_ciento(self) -> None:
        items = [{"precio_unitario": 12500, "cantidad": 1}]
        resultado = calcular_total_pedido(items, porcentaje_impuesto=100.0)
        self.assertEqual(
            resultado,
            {"subtotal": 12500.0, "impuesto": 12500.0, "total": 25000.0},
        )

    def test_limite_un_item_cantidad_minima_y_redondeo_decimal(self) -> None:
        items = [{"precio_unitario": 3333.33, "cantidad": 1}]
        resultado = calcular_total_pedido(items, porcentaje_impuesto=19.0)
        self.assertEqual(
            resultado,
            {"subtotal": 3333.33, "impuesto": 633.33, "total": 3966.66},
        )

    def test_error_pedido_vacio_lanza_value_error(self) -> None:
        with self.assertRaisesRegex(
            ValueError, "Debe agregar al menos un producto al pedido"
        ):
            calcular_total_pedido([], porcentaje_impuesto=19.0)

    def test_error_cantidad_cero_o_negativa_lanza_value_error(self) -> None:
        items = [{"precio_unitario": 18000, "cantidad": 0}]
        with self.assertRaisesRegex(ValueError, "cantidad"):
            calcular_total_pedido(items, porcentaje_impuesto=19.0)

    def test_error_precio_negativo_o_impuesto_fuera_de_rango(self) -> None:
        with self.assertRaisesRegex(ValueError, "precio"):
            calcular_total_pedido([{"precio_unitario": -5000, "cantidad": 1}])
        with self.assertRaisesRegex(ValueError, "impuesto"):
            calcular_total_pedido(
                [{"precio_unitario": 10000, "cantidad": 1}],
                porcentaje_impuesto=105.0,
            )


if __name__ == "__main__":
    unittest.main()
