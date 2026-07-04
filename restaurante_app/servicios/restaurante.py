class Restaurante:
    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        
        self._lista_productos = []

    def registrar_producto(self, nuevo_producto):
        self._lista_productos.append(nuevo_producto)
        print(f"  -> Guardado en sistema: {nuevo_producto.obtener_nombre()}")

    def mostrar_menu(self):
        print(f"\n=======================================================")
        print(f"            MENÚ OFICIAL: {self.nombre_restaurante.upper()} ")
        print(f"=======================================================")
        
        if not self._lista_productos:
            print("El menú no tiene productos registrados.")
            return

        
        for producto_item in self._lista_productos:
            
            print(producto_item.mostrar_informacion())
        print("=======================================================\n")