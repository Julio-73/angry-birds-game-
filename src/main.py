"""
Punto de entrada principal del juego Angry Birds
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game import Game

def main():
    """Función principal del juego"""
    print("Iniciando Angry Birds Game...")
    
    try:
        # Crear e iniciar el juego
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error al ejecutar el juego: {e}")
        input("Presiona Enter para salir...")

if __name__ == "__main__":
    main()
