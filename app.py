import tkinter as tk
from PIL import Image, ImageDraw
import tensorflow as tf

#import the model only once
model = tf.keras.models.load_model("model.keras")

#Create window and canvas
WIDTH, HEIGHT = 280, 280
window = tk.Tk()
window.title("Lector de Números")

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

#Create the invisible image on memory
#  
image = Image.new("L", (WIDTH, HEIGHT), 255)
drawing = ImageDraw.Draw(image)

def draw(evento):
    x, y = evento.x, evento.y
    radio = 10  
    canvas.create_oval(x - radio, y - radio, x + radio, y + radio, fill="black", outline="black")
    drawing.ellipse([x - radio, y - radio, x + radio, y + radio], fill=0, outline=0)

def clear():
    canvas.delete("all")
    drawing.rectangle([0, 0, WIDTH, HEIGHT], fill=255)

# Connect mouse
canvas.bind("<B1-Motion>", draw)

# Buttom for clean
btn_clean = tk.Button(window, text="Clean", command=clear)
btn_clean.pack()

window.mainloop()