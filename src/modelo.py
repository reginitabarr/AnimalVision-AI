
import torch.nn as nn
from torchvision import models


def crear_mobilenet(num_clases=10):
    modelo = models.mobilenet_v2(weights=None)

    num_caracteristicas = modelo.classifier[1].in_features

    modelo.classifier[1] = nn.Linear(
        num_caracteristicas,
        num_clases
    )

    return modelo
