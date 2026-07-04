from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml, tipo_bebida, disponibilidad=True):
        
        super().__init__(nombre, precio, disponibilidad)
        
        self._volumen_ml = volumen_ml
        self._tipo_bebida = tipo_bebida

    
    def mostrar_informacion(self):
        estado = "Disponible" if self.obtener_disponibilidad() else "Agotado"
        return (f"Bebida: {self.obtener_nombre()} ({self._tipo_bebida}) | "
                f"Volumen: {self._volumen_ml}ml | Precio: ${self.obtener_precio():.2f} | [{estado}]")