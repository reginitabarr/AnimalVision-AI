# Caso de aplicación sectorial – AnimalVision AI

## 1. Sector seleccionado

El sector seleccionado es la conservación de fauna y el monitoreo de animales silvestres.

## 2. Problemática

Las organizaciones dedicadas a la conservación necesitan identificar especies animales a partir de fotografías. La clasificación manual puede requerir tiempo y personal especializado, especialmente cuando se trabaja con grandes cantidades de imágenes.

## 3. Propuesta de solución

AnimalVision AI propone utilizar Deep Learning y visión por computadora para clasificar imágenes de animales en diez categorías:

- Mariposa
- Gato
- Gallina
- Vaca
- Perro
- Elefante
- Caballo
- Oveja
- Araña
- Ardilla

El sistema utiliza MobileNetV2 mediante transferencia de aprendizaje y una interfaz Gradio para facilitar su uso.

## 4. Resultados experimentales

El modelo obtuvo:

- Exactitud en prueba: 97.28%.
- Exactitud en imágenes externas: 96%.
- Latencia promedio: 11.82 ms.
- Rendimiento aproximado: 84.58 FPS.

Estos resultados corresponden a las pruebas realizadas en este proyecto académico y no garantizan el mismo desempeño en condiciones de campo.

## 5. Beneficios potenciales

- Apoyar la clasificación inicial de fotografías.
- Reducir el tiempo de revisión manual.
- Facilitar el análisis de imágenes en proyectos educativos y ambientales.
- Servir como herramienta complementaria para investigadores.

## 6. Limitaciones

El sistema reconoce únicamente diez categorías y puede equivocarse ante especies no incluidas, imágenes de baja calidad o condiciones diferentes a las del entrenamiento. No sustituye la identificación realizada por especialistas.

## 7. Conclusión

AnimalVision AI demuestra el potencial del Deep Learning para apoyar tareas de clasificación de fauna. Como trabajo futuro, se propone ampliar las categorías, utilizar imágenes de cámaras trampa y evaluar el modelo con especialistas en conservación.
