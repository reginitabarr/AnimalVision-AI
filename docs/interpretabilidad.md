# Interpretabilidad del modelo mediante Grad-CAM

## Objetivo

Aplicar la técnica Grad-CAM (Gradient-weighted Class Activation Mapping) para visualizar las regiones de una imagen que influyen en las predicciones de MobileNetV2.

## Procedimiento

Se utilizó el modelo MobileNetV2 entrenado para clasificar imágenes de diez categorías de animales. Se seleccionó su última capa convolucional para generar un mapa de activación mediante Grad-CAM.

La prueba se realizó con una imagen de una vaca perteneciente a la categoría Cow.

## Resultado

El modelo clasificó correctamente la imagen como **Cow**.

Se generó una visualización Grad-CAM que superpone un mapa de calor sobre la imagen original. Las regiones resaltadas representan las zonas que más contribuyeron a la predicción del modelo.

## Limitaciones

Grad-CAM proporciona una explicación visual aproximada de las activaciones relacionadas con una predicción. No demuestra causalidad ni garantiza que el modelo haya utilizado exclusivamente las características visuales relevantes.

## Evidencia

La imagen generada se encuentra en:

`docs/figuras/gradcam_vaca.png`
