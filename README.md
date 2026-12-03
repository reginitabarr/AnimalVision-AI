# AnimalVision AI 🐾

## 1. Descripción del proyecto

Sistema inteligente de clasificación de animales mediante Deep Learning y visión por computadora. Su objetivo es identificar animales en imágenes dentro de diez categorías utilizando redes neuronales convolucionales.

El proyecto compara una CNN desarrollada desde cero con MobileNetV2 mediante transferencia de aprendizaje.

## 2. Integrantes

- Melany Regina Barrera Gaxiola

## 3. Dataset

Se utilizó el conjunto de datos **Animals-10**, obtenido de Hugging Face.

- **Fuente:** [Rapidata/Animals-10](https://huggingface.co/datasets/Rapidata/Animals-10)
- **Total de imágenes:** 23,554.
- **Número de clases:** 10.
- **Tamaño de entrada:** 224 × 224 píxeles.

### Categorías

Butterfly, Cat, Chicken, Cow, Dog, Elephant, Horse, Sheep, Spider y Squirrel.

La distribución de clases es desigual, por lo que se utilizaron pesos de clase durante el entrenamiento.

Para más información, consultar [MODEL_CARD.md](MODEL_CARD.md).

## 4. Arquitecturas utilizadas

### CNN propia

Red neuronal convolucional desarrollada desde cero con tres bloques convolucionales, Batch Normalization, ReLU, Max Pooling y una capa clasificadora final.

### MobileNetV2

Arquitectura preentrenada mediante transferencia de aprendizaje. Se sustituyó la última capa clasificadora para reconocer las diez categorías del proyecto.

## 5. Resultados principales

Exactitud obtenida en el conjunto de prueba:

| Modelo | Exactitud |
|---|---:|
| CNN propia | 56.34% |
| MobileNetV2 | 97.28% |

MobileNetV2 obtuvo el mejor resultado, superando a la CNN propia por 40.94 puntos porcentuales.

## 6. Instalación y reproducción

Clonar el repositorio:

```bash
git clone https://github.com/reginitabarr/AnimalVision-AI.git
cd AnimalVision-AI
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
python app/app.py
```

El modelo entrenado debe estar disponible en `app/mejor_mobilenet.pth`.

## 7. Aplicación

La aplicación permite cargar una imagen y obtener las tres predicciones principales del modelo MobileNetV2.

## 8. Limitaciones

- Reconoce únicamente diez categorías de animales.
- Clasifica la imagen completa y no dibuja cuadros delimitadores.
- Puede presentar errores con imágenes borrosas, oscuras o fuera de las categorías conocidas.
- Sus resultados dependen de la calidad y representatividad de los datos.

## 9. Uso de inteligencia artificial generativa

Se utilizaron herramientas de inteligencia artificial generativa como apoyo para la orientación, documentación, organización y resolución de dudas durante el desarrollo del proyecto. La implementación y evaluación se realizaron en Google Colab con Python y PyTorch.

## 10. Licencia

Este proyecto se distribuye bajo la licencia MIT. Consultar el archivo [LICENSE](LICENSE).

## video. demo

[Ver demostración de AnimalVision AI](https://drive.google.com/file/d/1xPSmDJ6MMPqXT0DxcBPc0x9InPwBMNXE/view?usp=sharing)


