import tkinter as tk

root = tk.Tk()
root.overrideredirect(True)  # hilangkan frame
root.configure(bg="blue")

# ambil resolusi layar
w = root.winfo_screenwidth()
h = root.winfo_screenheight()
root.geometry(f"{w}x{h}+0+0")  # paksa ukuran sesuai layar

label = tk.Label(root, text="Silahkan tap 1 kali lagi",
                 font=("Arial", 40), bg="blue", fg="white")
label.pack(expand=True)

root.mainloop()
