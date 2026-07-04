# Sistema de Gestión de Restaurante (restaurante_app)

### 👤 Información del Estudiante
* **Nombre Completo:** Pablo Javier Yanza Delgado
* **Asignatura:** Programación Orientada a Objetos
* **Actividad:** Tarea Práctica - Semana 6

---

## 📝 Descripción del Sistema
Este sistema es una solución digital modular diseñada para administrar el catálogo de productos de un restaurante. Permite registrar dinámicamente comidas y bebidas en un inventario centralizado controlado por una clase de servicio, gestionando de forma automatizada su disponibilidad y precios bajo reglas de negocio estrictas.

---

## 📋 Estructura Estricta del Proyecto

El código fuente se organizó respetando la arquitectura modular solicitada por la guía docente:

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py          # Clase padre (Producto)
│   ├── platillo.py          # Clase hija (Platillo)
│   └── bebida.py            # Clase hija (Bebida)
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py       # Clase de servicio (Administración)
│
├── main.py                  # Punto de arranque de la aplicación
└── README.md                # Documentación del proyecto