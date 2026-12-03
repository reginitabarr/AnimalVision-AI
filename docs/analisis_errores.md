# Análisis de errores de clasificación – AnimalVision AI

## 1. Resultados generales

MobileNetV2 obtuvo una precisión de **97.28%** sobre un conjunto de prueba de 3,534 imágenes.

Durante la evaluación se identificaron **96 imágenes clasificadas incorrectamente**.

## 2. Análisis de cinco errores

| Clase real | Predicción | Posible causa |
|---|---|---|
| Dog | Cat | Similitud visual en el pelaje, tamaño o postura. |
| Sheep | Dog | El pelaje pudo dificultar la identificación. |
| Cow | Dog | Características distintivas poco visibles. |
| Squirrel | Cat | Similitud en el pelaje o encuadre. |
| Squirrel | Chicken | Posible influencia del fondo o visibilidad limitada. |

## 3. Posibles causas de los errores

Los errores pueden estar relacionados con:

- Similitudes visuales entre distintas especies.
- Variaciones en la iluminación.
- Fondos que distraen al modelo.
- Posiciones y ángulos diferentes de los animales.
- Oclusiones o características poco visibles.

## 4. Conclusión

Aunque MobileNetV2 obtuvo una precisión elevada, todavía presenta dificultades para distinguir algunas especies con características visuales similares.

Este análisis demuestra que un modelo de Deep Learning puede cometer errores incluso después de un entrenamiento exitoso. Por ello, es importante evaluar sus resultados y reconocer sus limitaciones antes de utilizarlo en aplicaciones reales.
