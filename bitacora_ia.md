# Bitácora de uso de IA

Proyecto: Sistema web de gestión de productos y facturación para restaurantes de Neiva
Estudiante: Mariana Rujana Quintero
Funcionalidad: HU-06 Calcular el total del pedido aplicando el impuesto configurado
Asistente usado: ChatGPT / Asistente de código en IDE (modo chat y refactorización)

## Entradas

### Entrada 1

- **Fecha:** 2026-11-06
- **Prompt o sugerencia:** «Con base en el escenario 1 y 2 de HU-06 (subtotal $43.000 con 19 % = $51.170 y error si el carrito está vacío), propón casos de prueba límite y de error para calcular_total_pedido antes de implementar la función.»
- **Decisión:** Aceptada
- **Por qué:** Cubre exactamente los casos normales, límites (impuesto 0 % y 100 %, redondeo decimal) y escenarios de error exigidos por el contrato de HU-06 sin alterar el comportamiento esperado.
- **Verificación:** Revisé cada caso contra la tabla de ejemplos del `README.md` y ejecuté la suite antes de implementar para confirmar que las 8 pruebas fallaran en rojo (`NotImplementedError`).
- **Commit relacionado:** `01fef88` — `test(HU-06): contrato y pruebas de cálculo de total de pedido (en rojo)`

### Entrada 2

- **Fecha:** 2026-11-06
- **Prompt o sugerencia:** El asistente propuso importar `decimal.Decimal` y `numpy` para redondear montos monetarios y vectorizar la suma de ítems del pedido.
- **Decisión:** Rechazada
- **Por qué:** Agregar `numpy` introduce una dependencia externa pesada innecesaria para pedidos de restaurante de menos de 50 líneas, y devolver objetos `Decimal` rompería el contrato de la API JSON (`float` redondeado a 2 decimales) definido en el `ADR-001` de la Semana 4.
- **Verificación:** Mantuve tipos nativos `float` con `round(..., 2)` usando solo la librería estándar de Python y validé los valores exactos con las 8 pruebas unitarias.
- **Commit relacionado:** `0d9fea6` — `feat(HU-06): implementar calcular_total_pedido con validaciones (en verde)`

### Entrada 3

- **Fecha:** 2026-11-06
- **Prompt o sugerencia:** «Implementa calcular_total_pedido cumpliendo este contrato y pasando estas 8 pruebas unitarias.» El asistente entregó una función que calculaba el subtotal e impuesto pero usaba `assert items` para validar la lista vacía y no validaba valores booleanos (`True`/`False`) como enteros.
- **Decisión:** Aceptada con cambios
- **Por qué:** En Python `assert` se desactiva si se ejecuta con optimización (`python -O`) y lanza `AssertionError` en lugar del `ValueError` exigido por el contrato; además `isinstance(True, int)` es `True` en Python.
- **Verificación:** Reemplacé `assert` por validaciones explícitas con `raise ValueError(...)`, agregué comprobación `isinstance(..., bool)` y ejecuté las 8 pruebas unitarias hasta quedar todas en verde.
- **Commit relacionado:** `0d9fea6` — `feat(HU-06): implementar calcular_total_pedido con validaciones (en verde)`

### Entrada 4

- **Fecha:** 2026-11-06
- **Prompt o sugerencia:** El asistente sugirió devolver un diccionario extendido con campos extra como `"moneda": "COP"` y `"fecha_calculo"` dentro de `calcular_total_pedido`.
- **Decisión:** Rechazada
- **Por qué:** Esos campos no forman parte del contrato documentado en el `README.md` ni de la entidad `Pedido` del modelo de datos de Semana 4, por lo que romperían las aserciones exactas de diccionario en las pruebas unitarias.
- **Verificación:** Contrasté las claves retornadas contra el contrato del `README.md` (`subtotal`, `impuesto`, `total`) y verifiqué con `assertEqual` en `tests/test_calculo_pedido.py`.
- **Commit relacionado:** `0d9fea6` — `feat(HU-06): implementar calcular_total_pedido con validaciones (en verde)`

### Entrada 5

- **Fecha:** 2026-11-06
- **Prompt o sugerencia:** «Con todas las pruebas en verde, refactoriza calcular_total_pedido para eliminar valores mágicos (19.0, 100.0, 2) y separar la validación de cada línea del pedido sin cambiar el comportamiento.»
- **Decisión:** Aceptada con cambios
- **Por qué:** Extraer las constantes `IMPUESTO_POR_DEFECTO`, `IMPUESTO_MINIMO`, `IMPUESTO_MAXIMO`, `DECIMALES_MONEDA` y la función privada `_validar_y_calcular_linea` mejora la legibilidad y reduce la complejidad; ajusté los nombres al español para mantener coherencia con el dominio del proyecto.
- **Verificación:** Ejecuté `python -m unittest discover -s tests -v` tras el refactor sin modificar ni una sola línea de `tests/test_calculo_pedido.py`, confirmando las 8 pruebas en verde.
- **Commit relacionado:** `c64f31f` — `refactor(HU-06): extraer constantes y validación por ítem manteniendo pruebas en verde`

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 1 |
| Aceptadas con cambios | 2 |
| Rechazadas | 2 |

## Errores que atraparon las pruebas

En la primera versión generada por el asistente, el impuesto se aplicaba dentro del ciclo ítem por ítem y se redondeaba en cada iteración (`round(precio * cantidad * 0.19, 2)`), lo que provocó una diferencia de redondeo acumulativo frente al cálculo sobre el subtotal global en `test_limite_un_item_cantidad_minima_y_redondeo_decimal` y en pedidos con múltiples ítems. Además, la primera propuesta lanzaba `AssertionError` en lugar de `ValueError` en `test_error_pedido_vacio_lanza_value_error`. Ambas fallas fueron detectadas al ejecutar las pruebas escritas previamente y corregidas antes del commit en verde.

## Reflexión final (5 a 8 líneas)

El asistente de código me ayudó más a acelerar la generación de casos límite de prueba y a estructurar la refactorización final extrayendo constantes y una función auxiliar cohesiva sin alterar la interfaz pública. Las pruebas escritas antes del código atraparon dos defectos críticos: el uso de `assert` en lugar de `ValueError` para pedidos vacíos y un error de redondeo parcial ítem por ítem que desviaba el total calculado. En la próxima funcionalidad definiré desde el primer prompt las reglas exactas de redondeo monetario y los tipos de excepción esperados para evitar retrabajo en la implementación inicial.
