# 🏗️ Tutorial 01 - Django SOLID

## Evolución de Arquitectura: De Spaghetti Code a Arquitectura Empresarial

### 👨‍💻 Autor

**Samuel Salazar**

---

# 📌 1. Objetivo

El objetivo de este proyecto es transformar una funcionalidad de negocio (compra rápida de un libro) desde una implementación acoplada (tipo *spaghetti code*) hacia una arquitectura desacoplada, aplicando:

* Principios **SOLID**
* Patrón **Service Layer**
* Separación por capas (**Domain / Infra / Application**)
* Uso de **Class-Based Views (CBV)**

---

# 🧱 2. Arquitectura del Proyecto

```text
tienda_app/
├── domain/        # Lógica pura del negocio (reglas, interfaces)
├── infra/         # Implementaciones externas (logs, pagos, etc.)
├── services.py    # Orquestación del caso de uso
├── views.py       # Capa de presentación (HTTP)
├── models.py      # Modelos de datos
├── templates/     # HTML
```

---

# ⚙️ 3. Tecnologías Utilizadas

* Python 3.x
* Django 5.x
* SQLite (por defecto)

---

# 🚀 4. Funcionalidad Implementada

Se desarrolló una funcionalidad de:

## 🛒 Compra Rápida de Libros

Flujo:

1. El usuario accede a `/compra-rapida/<id>/`
2. Visualiza el libro y su precio con IVA
3. Realiza la compra
4. El sistema:

   * Verifica inventario
   * Calcula impuestos
   * Procesa pago
   * Descuenta stock
   * Registra la orden
   * Genera log de auditoría

---

# 🧠 5. Aplicación de Principios SOLID

## ✅ SRP (Single Responsibility Principle)

Cada componente tiene una única responsabilidad:

* `views.py` → manejo HTTP
* `services.py` → lógica de negocio
* `impuestos.py` → cálculo de IVA
* `gateways.py` → procesamiento de pago

---

## ✅ OCP (Open/Closed Principle)

El sistema permite extender comportamiento sin modificar código existente:

Ejemplo:

```python
class OtroProcesadorPago(ProcesadorPago):
```

---

## ✅ DIP (Dependency Inversion Principle)

El servicio no depende de implementaciones concretas:

```python
class CompraRapidaService:
    def __init__(self, procesador_pago):
```

Se inyecta la dependencia:

```python
CompraRapidaService(BancoNacionalProcesador())
```

---

# 🧩 6. Service Layer

El núcleo del sistema es:

```python
class CompraRapidaService:
```

Responsabilidades:

* Validar inventario
* Calcular total con IVA
* Procesar pago
* Actualizar stock
* Crear orden

Esto desacopla completamente la lógica del framework.

---

# 🔌 7. Infraestructura (Gateway)

```python
class BancoNacionalProcesador(ProcesadorPago):
```

Implementa el pago y genera el log:

```text
pagos_locales_SAMUEL_SALAZAR.log
```

---

# 📄 8. Evidencia de Ejecución

Archivo generado:

```text
pagos_locales_SAMUEL_SALAZAR.log
```

Contenido:

```text
[2026-04-14 20:25:35] Transaccion exitosa por: $178.5
[2026-04-14 20:25:48] Transaccion exitosa por: $238.0
[2026-04-14 20:25:58] Transaccion exitosa por: $214.2
```

✔ Se realizaron múltiples compras exitosas
✔ Se registraron correctamente en el log

---

# 🌐 9. Rutas del Sistema

```text
/compra-rapida/1/
/compra-rapida/2/
/compra-rapida/3/
```

---

# ⚠️ 10. Consideraciones

* La ruta `/` no está definida (no afecta funcionalidad)
* Se utiliza SQLite para simplicidad
* El sistema está en modo desarrollo

---

# 🧪 11. Verificación

Se verificó que:

* ✔ Se descuenta inventario correctamente
* ✔ Se crean órdenes en base de datos
* ✔ Se generan logs
* ✔ No hay lógica de negocio en la vista
* ✔ El sistema es extensible

---

# 🎯 12. Conclusión

Se logró transformar una implementación acoplada en una arquitectura desacoplada, logrando:

* Código más **mantenible**
* Código más **testeable**
* Separación clara de responsabilidades
* Aplicación real de principios SOLID

Este enfoque es escalable a sistemas empresariales reales.





