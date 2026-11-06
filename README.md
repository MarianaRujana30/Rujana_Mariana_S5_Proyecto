# Sistema Web de Gestión de Productos y Facturación para Restaurantes de Neiva

Proyecto final — Seminario Inteligencia Artificial Aplicada al Ciclo de Vida del Software.  
**Estudiante:** Mariana Rujana Quintero  
**Institución:** Fundación Tecnológica Jesús Oviedo Pérez (FET), Neiva-Huila  

---

## Funcionalidad de la semana 5

### Historia de usuario seleccionada (HU-06 — Prioridad: Must)

> **HU-06.** Como cajero, quiero calcular el total del pedido aplicando el impuesto configurado para cobrar el valor exacto sin calculadora. *(Necesidad de origen: N-05)*.

* **Escenario 1 (éxito — Cálculo de total con impuesto):** Dado que un pedido tiene un subtotal de `$43.000` y el porcentaje de impuesto vigente es `19 %`, cuando el sistema calcula el total del pedido, entonces el valor total calculado es `$51.170`.
* **Escenario 2 (error — Pedido sin productos):** Dado que el pedido actual tiene `0` ítems agregados, cuando el cajero intenta calcular el total o pasar a cobro, entonces el sistema bloquea la operación y muestra el mensaje `"Debe agregar al menos un producto al pedido"`.

---

### Contrato de la función

* **Ubicación:** `src/facturacion/calculo_pedido.py`
* **Firma con tipos:**
  ```python
  def calcular_total_pedido(
      items: list[dict[str, float | int]],
      porcentaje_impuesto: float = 19.0,
  ) -> dict[str, float]:
  ```
* **Qué recibe:**
  * `items` (`list[dict[str, float | int]]`): lista no vacía de ítems del pedido; cada diccionario contiene `"precio_unitario"` (`float | int > 0`) y `"cantidad"` (`int > 0`).
  * `porcentaje_impuesto` (`float`, por defecto `19.0`): porcentaje de impuesto entre `0.0` y `100.0` inclusive (por ejemplo, `19.0` representa el `19 %`).
* **Qué devuelve:**
  * `dict[str, float]` con tres claves redondeadas a 2 decimales:
    * `"subtotal"`: suma de `precio_unitario * cantidad` de todos los ítems.
    * `"impuesto"`: valor monetario del impuesto (`subtotal * (porcentaje_impuesto / 100)`).
    * `"total"`: suma exacta de `"subtotal" + "impuesto"`.
* **Supuestos y casos límite:**
  * Se asume que el impuesto se calcula sobre el subtotal acumulado del pedido y se redondea a 2 decimales con `round(..., 2)`.
  * **Caso límite 1:** Impuesto en `0.0 %` (productos exentos, vinculado a pregunta pendiente `P-01`), donde `"impuesto"` es `0.0` y `"total" == "subtotal"`.
  * **Caso límite 2:** Impuesto en el límite superior `100.0 %`, donde `"total"` duplica el `"subtotal"`.
  * **Caso límite 3:** Un único ítem con cantidad mínima (`1`) y valores decimales que requieren redondeo exacto.
  * **Casos de error (`ValueError`):** Lista `items` vacía (`"Debe agregar al menos un producto al pedido"`), cantidad menor o igual a `0`, precio unitario menor o igual a `0`, o `porcentaje_impuesto` fuera del rango `[0.0, 100.0]`.

#### Ejemplos de entrada y salida

| Caso | Entrada (`items`, `porcentaje_impuesto`) | Salida esperada (`dict`) |
| :--- | :--- | :--- |
| **Ejemplo 1 (Escenario HU-06)** | `[{"precio_unitario": 18000, "cantidad": 2}, {"precio_unitario": 7000, "cantidad": 1}]`, `19.0` | `{"subtotal": 43000.0, "impuesto": 8170.0, "total": 51170.0}` |
| **Ejemplo 2 (Impuesto 0 % — Límite)** | `[{"precio_unitario": 15000, "cantidad": 1}]`, `0.0` | `{"subtotal": 15000.0, "impuesto": 0.0, "total": 15000.0}` |
| **Ejemplo 3 (Pedido vacío — Error)** | `[]`, `19.0` | Lanza `ValueError("Debe agregar al menos un producto al pedido")` |

---

### Cómo ejecutar las pruebas

```bash
# Opción 1: con pytest
pytest -v

# Opción 2: con la librería estándar de Python (sin instalar dependencias)
python -m unittest discover -s tests -v
```
