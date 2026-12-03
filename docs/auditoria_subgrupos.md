# Auditoría por subgrupos – AnimalVision AI

## 1. Objetivo

Analizar si las condiciones visuales de las imágenes pueden influir en las predicciones del modelo MobileNetV2.

## 2. Grupos evaluados

Se consideraron las siguientes condiciones:

- Imagen original.
- Rotación de 30 grados.
- Aumento de brillo.
- Disminución de brillo.
- Desenfoque.

## 3. Resultados observados

Se realizaron pruebas exploratorias con imágenes de vaca, mariposa y araña.

En las 15 evaluaciones realizadas, el modelo mantuvo la clasificación correcta. Sin embargo, la confianza disminuyó en algunas imágenes con desenfoque, especialmente en la vaca (45.29%) y la mariposa (73.99%).

## 4. Interpretación

Los resultados sugieren que el modelo puede mantener sus predicciones ante algunas modificaciones visuales. No obstante, el desenfoque puede reducir la confianza de sus resultados.

## 5. Limitaciones

Esta evaluación no constituye una auditoría estadística completa por subgrupos, debido al tamaño reducido de la muestra y a que solo se analizaron tres imágenes. Tampoco permite concluir que el modelo tenga el mismo rendimiento en todas las clases o condiciones reales.

## 6. Trabajo futuro

Se propone evaluar todas las clases con muestras más amplias, separar los resultados por categoría y condición visual, y comparar métricas como exactitud, precisión, recall y F1-score.

## 7. Conclusión

La evaluación exploratoria permite identificar condiciones que podrían afectar el comportamiento del modelo. Se requiere una auditoría más amplia para establecer conclusiones sólidas sobre su desempeño en distintos subgrupos.
