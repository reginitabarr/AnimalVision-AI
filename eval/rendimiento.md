
# Rendimiento y latencia - AnimalVision AI

## Objetivo
Medir el tiempo de inferencia de MobileNetV2 en GPU.

## Configuración
- Modelo: MobileNetV2
- Dispositivo: CUDA
- Tamaño de entrada: 224 x 224 píxeles
- Lote: 1 imagen
- Calentamiento: 20 iteraciones
- Mediciones: 100 iteraciones

## Resultados
- Latencia promedio: 11.82 ms
- FPS aproximados: 84.58

## Análisis
El modelo alcanza aproximadamente 84.58 FPS en las
condiciones de prueba, superando el requisito de
10 FPS establecido para el proyecto.

La latencia promedio fue de 11.82 milisegundos,
inferior al límite de 100 ms.

## Limitaciones
La medición corresponde únicamente a la inferencia
del modelo en GPU. No incluye captura de cámara,
procesamiento de video ni tiempo de interfaz.
El rendimiento puede variar según el hardware
y las condiciones de ejecución.
