from PIL import Image
from pathlib import Path

# Carpeta principal
carpeta = Path("media")

# Carpeta donde se guardarán las imágenes nuevas
destino = Path("media_optimizada")

destino.mkdir(parents=True, exist_ok=True)

extensiones = [".jpg", ".jpeg", ".png"]

for archivo in carpeta.rglob("*"):

    if archivo.is_file() and archivo.suffix.lower() in extensiones:

        try:
            with Image.open(archivo) as imagen:

                if imagen.mode not in ("RGB", "RGBA"):
                    imagen = imagen.convert("RGB")

                ruta = destino / archivo.relative_to(carpeta)
                ruta = ruta.with_suffix(".webp")
                ruta.parent.mkdir(parents=True, exist_ok=True)

                imagen.save(ruta, "WEBP", quality=75)

                print("Optimizada:", archivo.name)

        except Exception as error:
            print("Error:", archivo.name, error)

print("¡Todas las imágenes fueron optimizadas!")