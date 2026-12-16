import base64, qrcode
import tkinter as tk
from PIL import ImageTk

def generate_qr(uname, seed):
    encoded_seed = base64.b32encode(seed).decode("ascii")
    issuer="Auténtico%20TOTP"
    uri="otpauth://totp/"+issuer+":"+uname+"?secret="+encoded_seed+"&issuer="+issuer+"&algorithm=SHA256&digits=6&period=30"
    qr = qrcode.make(uri)
    return qr, uri

def show_qr(uname, seed):
    qr, uri = generate_qr(uname, seed)
    root = tk.Tk()
    img = ImageTk.PhotoImage(qr.get_image())

    label = tk.Label(root, image=img)
    label.image = img #type:ignore
    label.pack()

    print(f"{uri}\nCierre la imagen para volver al menú.")
    root.mainloop()

if __name__=="__main__":
    qr = qrcode.make("googles.com")
    #show_qr(qr)
    print("Listo")
