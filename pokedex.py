"""
Proyecto: Pokédex - Manejo de Excepciones y Control de Errores
Autor: Jose Murillo
Fecha: 22/12/2026
Descripción: Programa que simula un sistema de búsqueda de Pokémon,
utilizando bloques try-except para validar las entradas del usuario
y anticipar posibles errores.
"""

def buscar_pokemon():
    """
    Solicita al usuario el nombre de un Pokémon y valida la entrada.
    Detecta si se ingresan números o valores nulos y muestra
    mensajes de error personalizados.
    """
    print("🎮 ¡Bienvenido a la Pokédex!")
    print("Escribe el nombre de un Pokémon para buscarlo.")
    print("Escribe 'salir' para cerrar el programa.\n")
    
    while True:
        try:
            # Solicitar entrada al usuario
            entrada = input("🔍 Nombre del Pokémon: ")
            
            # ⚠️ Detectar si el usuario cierra el programa
            if entrada.lower() == "salir":
                print("\n👋 ¡Gracias por usar la Pokédex!")
                break
            
            # ⚠️ Validar que no esté vacío
            if not entrada.strip():
                raise ValueError("El nombre no puede estar vacío. Por favor, escribe algo.")
            
            # ⚠️ Detectar si contiene números
            if any(caracter.isdigit() for caracter in entrada):
                raise TypeError("❌ Error: No puedes usar números. El nombre de un Pokémon solo tiene letras.")
            
            # ✅ Si todo está bien, mostrar resultado de búsqueda
            print(f"✅ Buscando a: '{entrada.capitalize()}'...")
            print(f"🔎 ¡'{entrada.capitalize()}' encontrado en la Pokédex!\n")
        
        # 🚨 Capturar error de valor nulo o incorrecto
        except ValueError as error:
            print(f"⚠️  {error}\n")
        
        # 🚨 Capturar error de tipo (cuando ingresa números)
        except TypeError as error:
            print(f"{error}\n")
        
        # 🚨 Capturar cualquier otra interrupción inesperada
        except KeyboardInterrupt:
            print("\n\n⏹️  Programa interrumpido por el usuario.")
            break
        
        finally:
            # Este bloque siempre se ejecuta, sin importar si hubo error o no
            pass


# Ejecutar el programa
if __name__ == "_main_":
    buscar_pokemon()