import requests
import tkinter as tk
from PIL import Image, ImageTk
from io import BytesIO


def generate_cat():
    window.update()
    response = requests.get("https://cataas.com/cat")
    image_data = Image.open(BytesIO(response.content))
    image_data =image_data.resize((400, 400))
    photo = ImageTk.PhotoImage(image_data)
    label.config(image=photo)
    label.image = photo

window = tk.Tk()
window.configure(bg = "#FFFFFF")
window.title("Get a random cat")
window.geometry(f"{400}x{400}")

button = tk.Button(window, text = "Get Cat", fg = "#FFFFFF",bg = "#290976",command = generate_cat)
button.pack(pady=10)
label = tk.Label(window)
label.pack()
generate_cat()
window.mainloop()