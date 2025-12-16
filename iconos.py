from PIL import Image, ImageDraw

def generar_icono(color):
    # Crea una imagen 64x64 para la bandeja
    img = Image.new("RGB", (64, 64), color)
    draw = ImageDraw.Draw(img)
    # circulo centrado
    draw.ellipse((10, 10, 54, 54), fill=color)
    return img
