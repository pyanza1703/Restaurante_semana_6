from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def ejecutar_sistema():
    
    mi_restaurante = Restaurante("Asador Central")

    print("--- 1. CREACIÓN Y REGISTRO DE PRODUCTOS ---")
    
    primer_platillo = Platillo("Corte de Picaña", 16.90, "Plato Fuerte", "25 min")
    segundo_platillo = Platillo("Empanadas de Viento", 3.00, "Entrada", "10 min", disponibilidad=False)
    
    primera_bebida = Bebida("Limonada de Coco", 3.50, 450, "Fría")
    segunda_bebida = Bebida("Té Verde Orgánico", 2.20, 300, "Caliente")

    
    mi_restaurante.registrar_producto(primer_platillo)
    mi_restaurante.registrar_producto(segundo_platillo)
    mi_restaurante.registrar_producto(primera_bebida)
    mi_restaurante.registrar_producto(segunda_bebida)

    
    mi_restaurante.mostrar_menu()

    print("--- 2. VALIDACIÓN DE RESTRICCIONES DE PRECIO ---")
    
    print("\nProbando asignación de precio negativo (-3.50):")
    primer_platillo.cambiar_precio(-3.50)

    print("\nProbando asignación de precio igual a cero (0.00):")
    primer_platillo.cambiar_precio(0.00)

    print("\nProbando asignación de precio correcta (18.50):")
    primer_platillo.cambiar_precio(18.50)

    
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    
    ejecutar_sistema()