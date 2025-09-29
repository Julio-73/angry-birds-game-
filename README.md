# Angry Birds Game

Un juego inspirado en Angry Birds desarrollado en Python usando Pygame y Pymunk para la simulación física.

## Características

- **Física realista**: Utiliza Pymunk para simulación física precisa
- **Múltiples niveles**: 4 niveles únicos con diferentes estructuras
- **Tipos de pájaros**: Pájaros rojos, azules y amarillos con habilidades especiales
- **Materiales variados**: Madera, piedra y hielo con diferentes propiedades
- **Cerdos defensivos**: Cerdos de diferentes tamaños y resistencias
- **Sistema de puntuación**: Puntos por destruir cerdos y estructuras

## Requisitos

- Python 3.7+
- Pygame
- Pymunk

## Instalación

1. Clona o descarga este repositorio
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Cómo jugar

1. Ejecuta el juego:
   ```bash
   python src/main.py
   ```

2. **Controles**:
   - **Click y arrastra**: Tensar la resortera
   - **Suelta**: Lanzar el pájaro
   - **Espacio**: Debug - pasar nivel (desarrollo)
   - **R**: Reiniciar nivel

3. **Objetivo**: Destruye todos los cerdos para completar el nivel

## Estructura del proyecto

```
juego/
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuración del juego
│   ├── bird.py            # Clase del pájaro
│   ├── pig.py             # Clase del cerdo
│   ├── obstacle.py        # Obstáculos y estructuras
│   ├── slingshot.py       # Resortera
│   ├── level.py           # Niveles del juego
│   ├── game.py            # Controlador principal
│   └── main.py            # Punto de entrada
├── assets/
│   ├── images/            # Imágenes del juego
│   ├── sounds/            # Efectos de sonido
│   └── fonts/             # Fuentes
├── requirements.txt       # Dependencias
├── README.md             # Este archivo
└── LICENSE               # Licencia
```

## Tipos de pájaros

- **Rojo**: Pájaro estándar, sin habilidad especial
- **Azul**: Se divide en múltiples pájaros pequeños
- **Amarillo**: Gana velocidad al activar su habilidad

## Tipos de materiales

- **Madera**: Fácil de destruir, buena para estructuras básicas
- **Piedra**: Resistente, requiere más fuerza para destruir
- **Hielo**: Frágil pero muy resbaladizo

## Desarrollo

Para contribuir al proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature
3. Implementa tus cambios
4. Asegúrate de que el código funcione correctamente
5. Envía un pull request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

## Créditos

Desarrollado como proyecto educativo usando Pygame y Pymunk.
