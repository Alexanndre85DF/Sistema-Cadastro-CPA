from PIL import Image, ImageDraw, ImageFont
import os

# Criar uma nova imagem com fundo transparente
size = (256, 256)
image = Image.new('RGBA', size, (0, 0, 0, 0))
draw = ImageDraw.Draw(image)

# Desenhar um círculo azul como fundo
circle_color = (0, 123, 255, 255)  # Azul
draw.ellipse([20, 20, 236, 236], fill=circle_color)

# Adicionar texto "SRE"
try:
    # Tentar usar uma fonte do sistema
    font = ImageFont.truetype("arial.ttf", 100)
except:
    # Se não encontrar a fonte, usar a fonte padrão
    font = ImageFont.load_default()

# Adicionar o texto "SRE" em branco
text = "SRE"
text_color = (255, 255, 255, 255)  # Branco
text_bbox = draw.textbbox((0, 0), text, font=font)
text_width = text_bbox[2] - text_bbox[0]
text_height = text_bbox[3] - text_bbox[1]

# Centralizar o texto
x = (size[0] - text_width) // 2
y = (size[1] - text_height) // 2
draw.text((x, y), text, font=font, fill=text_color)

# Salvar como ICO
image.save("icone.ico", format="ICO", sizes=[(256, 256)]) 