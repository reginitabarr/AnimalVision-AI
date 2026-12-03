
import torch
import torch.nn as nn
import gradio as gr

from torchvision import models, transforms
from PIL import Image

# Configuración
DISPOSITIVO = torch.device("cuda" if torch.cuda.is_available() else "cpu")

NOMBRES_CLASES = [
    "Butterfly", "Cat", "Chicken", "Cow", "Dog",
    "Elephant", "Horse", "Sheep", "Spider", "Squirrel"
]

# Transformación de imágenes
transformacion = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Crear MobileNetV2
modelo = models.mobilenet_v2(weights=None)
num_caracteristicas = modelo.classifier[1].in_features
modelo.classifier[1] = nn.Linear(
    num_caracteristicas, len(NOMBRES_CLASES)
)

from pathlib import Path

RUTA_MODELO = Path(__file__).resolve().parent / "mejor_mobilenet.pth"

estado = torch.load(
    RUTA_MODELO,
    map_location=DISPOSITIVO
)

modelo.load_state_dict(estado)
modelo.to(DISPOSITIVO)
modelo.eval()

# Clasificar imagen
def clasificar_animal(imagen):
    if imagen is None:
        return {"Sin imagen": 1.0}

    imagen = imagen.convert("RGB")
    tensor = transformacion(imagen).unsqueeze(0).to(DISPOSITIVO)

    with torch.no_grad():
        salida = modelo(tensor)
        probabilidades = torch.softmax(salida, dim=1)[0]

    resultados = {
        NOMBRES_CLASES[i]: float(probabilidades[i])
        for i in range(len(NOMBRES_CLASES))
    }

    return dict(
        sorted(resultados.items(), key=lambda x: x[1], reverse=True)
    )

# Interfaz
interfaz = gr.Interface(
    fn=clasificar_animal,
    inputs=gr.Image(type="pil", label="Sube una imagen de un animal"),
    outputs=gr.Label(num_top_classes=3, label="Resultado"),
    title="AnimalVision AI",
    description="Sistema inteligente de clasificación de animales mediante Deep Learning."
)

if __name__ == "__main__":
    interfaz.launch(share=True)

