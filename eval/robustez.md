# Evaluación de robustez – AnimalVision AI

## 1. Objetivo

Evaluar el comportamiento de MobileNetV2 ante modificaciones visuales que pueden presentarse en imágenes de animales.

## 2. Metodología

Se seleccionaron tres imágenes del conjunto de prueba correspondientes a las categorías Cow, Butterfly y Spider.

Cada imagen fue evaluada en cinco condiciones:
- Original.
- Rotación de 30 grados.
- Aumento de brillo.
- Reducción de brillo.
- Desenfoque gaussiano.

Se utilizó el modelo MobileNetV2 entrenado y se registró la clase predicha y su nivel de confianza.

## 3. Resultados

| Modificación | Cow | Butterfly | Spider |
|---|---:|---:|---:|
| Original | 99.64% | 100.00% | 99.94% |
| Rotación 30° | 98.39% | 99.98% | 99.77% |
| Más brillo | 99.40% | 99.99% | 99.93% |
| Menos brillo | 99.02% | 100.00% | 99.95% |
| Desenfoque | 45.29% | 73.99% | 99.89% |

Todas las versiones conservaron la clasificación correcta.

## 4. Análisis

El modelo mostró estabilidad ante los cambios de brillo y la rotación en las tres imágenes evaluadas.

El desenfoque tuvo un efecto diferente dependiendo de la categoría. En Cow, la confianza disminuyó a 45.29%, mientras que en Butterfly disminuyó a 73.99%. En Spider, se mantuvo en 99.89%.

Esto sugiere que la pérdida de detalles visuales puede afectar de manera diferente el reconocimiento de cada categoría.

## 5. Limitaciones

Esta evaluación es exploratoria y utiliza únicamente tres imágenes, por lo que no permite generalizar el comportamiento del modelo a todas las imágenes del conjunto de datos.

## 6. Conclusión

MobileNetV2 presentó un comportamiento favorable ante pequeñas rotaciones y cambios de iluminación en las imágenes seleccionadas. Sin embargo, se identificó sensibilidad al desenfoque en algunas categorías.

Se recomienda ampliar las pruebas con más imágenes y diferentes condiciones para obtener una evaluación de robustez más representativa.
