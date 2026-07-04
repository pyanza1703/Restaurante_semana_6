class Producto:
    def __init__(self, nombre, precio, disponibilidad=True):
        
        self._nombre = nombre
        self._precio = precio
        self._disponibilidad = disponibilidad

    
    def obtener_nombre(self):
        return self._nombre

    def obtener_precio(self):
        return self._precio

    def obtener_disponibilidad(self):
        return self._disponibilidad

    
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self._precio = nuevo_precio
            print(f"✓ Precio de '{self._nombre}' actualizado a ${nuevo_precio:.2f}")
        else:
            print("❌ Error: El precio debe ser estrictamente mayor a cero (no negativo ni cero).")

    
    def mostrar_informacion(self):
        estado = "Disponible" if self._disponibilidad else "Agotado"
        return f"Producto: {self._nombre} | Precio: ${self._precio:.2f} | Estado: {estado}"