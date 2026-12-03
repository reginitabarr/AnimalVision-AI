
# Evaluación OOD - AnimalVision AI

## Objetivo
Evaluar la capacidad de generalización de MobileNetV2
utilizando imágenes externas que no pertenecen al conjunto
de entrenamiento, validación o prueba original.

## Metodología
Se utilizaron 50 imágenes externas, distribuidas en 10
categorías, con 5 imágenes por categoría.

Cada imagen fue procesada con las mismas transformaciones
utilizadas durante el entrenamiento y clasificada por
MobileNetV2.

## Resultados

- Imágenes evaluadas: 50
- Clasificaciones correctas: 48
- Clasificaciones incorrectas: 2
- Exactitud OOD: 96%

## Errores identificados

| Clase real | Predicción | Confianza |
|---|---|---:|
| Cat | Dog | 66.84% |
| Cow | Horse | 51.76% |

## Análisis
El modelo obtuvo un 96% de exactitud en las imágenes
externas evaluadas. Esto indica un buen desempeño en esta
muestra fuera del conjunto original.

Los errores pueden estar relacionados con similitudes
visuales entre animales, características de las imágenes
o variaciones en las condiciones fotográficas.

Una imagen de gato fue clasificada correctamente con
35.24% de confianza, lo que muestra que una predicción
correcta no necesariamente implica alta confianza.

## Limitaciones
La evaluación contiene solamente 50 imágenes, cinco por
categoría. Por lo tanto, los resultados son exploratorios
y no representan una garantía de rendimiento general
en cualquier entorno real.

## Evidencia
Los resultados individuales se encuentran en:
`eval/resultados_ood.csv`
