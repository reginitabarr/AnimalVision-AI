# Análisis de costos y despliegue – AnimalVision AI

## 1. Recursos utilizados

El proyecto fue desarrollado utilizando herramientas gratuitas y de código abierto:

- Google Colab: entrenamiento y pruebas del modelo.
- Python y PyTorch: desarrollo del sistema.
- MobileNetV2: modelo de transferencia de aprendizaje.
- Hugging Face: acceso al conjunto de datos Animals-10.
- Gradio: creación de la interfaz de usuario.
- GitHub: almacenamiento del código y documentación.

## 2. Costos estimados

| Recurso | Costo |
|---|---:|
| Python y PyTorch | $0 MXN |
| Google Colab (versión gratuita) | $0 MXN |
| Hugging Face | $0 MXN |
| Gradio | $0 MXN |
| GitHub | $0 MXN |
| **Total de herramientas** | **$0 MXN** |

Los costos no incluyen electricidad, conexión a internet ni posibles servicios de pago futuros.

## 3. Despliegue

El sistema cuenta con una aplicación desarrollada con Gradio que permite cargar imágenes y obtener las tres predicciones principales del modelo.

Para ejecutarlo se requiere Python, las dependencias indicadas en `requirements.txt` y los pesos entrenados de MobileNetV2.

## 4. Requisitos de hardware

Se recomienda utilizar una GPU para acelerar las predicciones. En las pruebas realizadas en GPU se obtuvo una latencia promedio de 11.82 ms y aproximadamente 84.58 FPS.

## 5. Limitaciones

El rendimiento medido corresponde a inferencia por imagen y no incluye captura de cámara, procesamiento de video ni tiempos de interfaz. El despliegue en producción podría generar costos adicionales de alojamiento y procesamiento.

## 6. Conclusión

AnimalVision AI puede reproducirse con herramientas gratuitas. Su implementación a mayor escala requeriría evaluar los costos de infraestructura, almacenamiento y mantenimiento.
