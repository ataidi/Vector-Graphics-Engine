import cairo
import math

WIDTH, HEIGHT = 600, 600

# Création de la surface
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Fond noir
ctx.set_source_rgb(0, 0, 0)
ctx.paint()

# Dessin de la spirale
for i in range(200):
    angle = i * 0.1
    radius = i * 2

    x = 300 + math.cos(angle) * radius
    y = 300 + math.sin(angle) * radius

    ctx.set_source_rgba(1, 1, 1, 0.5)
    ctx.arc(x, y, 5, 0, 2 * math.pi)
    ctx.fill()

# Sauvegarde de l'image
surface.write_to_png("spiral.png")

print("Image enregistrée sous spiral.png")