
# Datasheet - Animals-10

## 1. Identificación
Nombre: Animals-10
Proyecto: AnimalVision AI
Fuente: https://huggingface.co/datasets/Rapidata/Animals-10

## 2. Descripción
Conjunto de datos de imágenes utilizado para entrenar y
evaluar un sistema de clasificación de animales mediante
Deep Learning.

## 3. Composición
- Total de imágenes: 23,554
- Número de clases: 10
- Formato: imágenes digitales
- Resolución de entrada del modelo: 224 x 224 píxeles

## 4. Categorías
Butterfly, Cat, Chicken, Cow, Dog, Elephant, Horse,
Sheep, Spider y Squirrel.

## 5. Preparación
Las imágenes fueron redimensionadas a 224 x 224 píxeles,
convertidas a tensores y normalizadas con estadísticas
de ImageNet.

## 6. División
- Entrenamiento: 16,487 imágenes
- Validación: 3,533 imágenes
- Prueba: 3,534 imágenes

Se utilizó una división estratificada con semilla 42,
manteniendo la proporción de las clases.

## 7. Calidad de etiquetas
Se realizó una revisión visual manual de 20 imágenes
seleccionadas del conjunto de entrenamiento.
Las 20 etiquetas revisadas fueron correctas.
No se encontraron errores en esta muestra.

## 8. Limitaciones y representatividad
El conjunto contiene imágenes de diez categorías,
pero no garantiza representar todas las razas,
edades, tamaños, fondos, condiciones de iluminación
o contextos en los que aparecen los animales.

La auditoría manual fue exploratoria y limitada a
20 imágenes.

## 9. Uso previsto
Entrenamiento, validación y evaluación de un clasificador
de imágenes de animales con fines académicos.

## 10. Consideraciones
Se recomienda revisar las condiciones de licencia y
atribución de la fuente original antes de redistribuir
las imágenes.
