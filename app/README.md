# AnimalVision AI - Aplicación

## Descripción
Aplicación de clasificación de animales mediante Deep Learning y visión por computadora.

## Modelo
Se utiliza MobileNetV2 con transferencia de aprendizaje, entrenada para reconocer 10 categorías de animales.

## Categorías
- Butterfly
- Cat
- Chicken
- Cow
- Dog
- Elephant
- Horse
- Sheep
- Spider
- Squirrel

## Archivos
- `app.py`: código de la aplicación.
- `mejor_mobilenet.pth`: pesos del modelo entrenado.
- `requirements.txt`: dependencias necesarias.

## Ejecución
Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
python app.py
```

La aplicación permite cargar una imagen y obtener las tres predicciones principales del modelo.
