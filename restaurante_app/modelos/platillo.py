from modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre, precio, tipo_platillo, tiempo_preparacion, disponibilidad=True):
        
        super().__init__(nombre, precio, disponibilidad)
        
        self._tipo_platillo = tipo_platillo
        self._tiempo_preparacion = tiempo_preparacion

    
    def mostrar_informacion(self):
        estado = "Disponible" if self.obtener_disponibilidad() else "Agotado"
        return (f"Platillo: {self.obtener_nombre()} ({self._tipo_platillo}) | "
                f"Preparación: {self._tiempo_preparacion} | Precio: ${self.obtener_precio():.2f} | [{estado}]")