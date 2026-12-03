# Model Card - AnimalVision AI

## 1. Información general

- **Nombre:** AnimalVision AI
- **Tipo:** Clasificación de imágenes.
- **Área:** Deep Learning y visión por computadora.
- **Arquitectura:** MobileNetV2.
- **Framework:** PyTorch.
- **Número de clases:** 10.

## 2. Objetivo

Clasificar imágenes de animales en diez categorías mediante un modelo de aprendizaje profundo.

## 3. Dataset

- **Fuente:** Rapidata/Animals-10 en Hugging Face.
- **Total de imágenes:** 23,554.
- **Categorías:** Butterfly, Cat, Chicken, Cow, Dog, Elephant, Horse, Sheep, Spider y Squirrel.
- **Tamaño de entrada:** 224 × 224 píxeles.

## 4. Entrenamiento

Se utilizó transferencia de aprendizaje con MobileNetV2 y pesos preentrenados. La última capa se adaptó para reconocer diez categorías.

## 5. Resultados

| Modelo | Exactitud en prueba |
|---|---:|
| CNN propia | 56.34% |
| MobileNetV2 | 97.28% |

## 6. Uso previsto

Clasificación de imágenes de animales con fines educativos y demostrativos.

## 7. Limitaciones

- Clasifica una imagen completa, no detecta varios animales mediante cuadros delimitadores.
- Puede equivocarse con imágenes borrosas, oscuras o de animales poco visibles.
- Solo reconoce las diez categorías definidas.

## 8. Consideraciones éticas

El sistema es experimental y no debe utilizarse como sustituto del criterio de especialistas en situaciones que requieran identificación profesional de animales.
