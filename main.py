import tkinter as tk
import time
from multiprocessing import Process, Manager

def window2(shared_flag):
    root = tk.Tk()
    root.overrideredirect(True)
    root.configure(bg="black")

    # selalu di atas + transparansi 80%
    root.attributes("-topmost", True)
    root.wm_attributes("-alpha", 0.8)

    w = root.winfo_screenwidth()
    h = root.winfo_screenheight()
    win_w = int(w * 1.0)   # fullscreen
    win_h = int(h * 1.0)
    x = (w - win_w) // 2
    y = (h - win_h) // 2
    root.geometry(f"{win_w}x{win_h}+{x}+{y}")

    label = tk.Label(root, text="Blocking in progress...",
                     font=("Arial", 24), bg="black", fg="white")
    label.pack(expand=True, pady=20)

    def update_label():
        if shared_flag["stop"]:
            root.destroy()
            return
        if shared_flag["countdown"] > 0:
            label.config(text=f"Waiting... {shared_flag['countdown']} seconds remaining")
            root.after(500, update_label)
        else:
            label.config(text="Blocking finished!")
            root.after(1000, root.destroy)

    def stop_blocking():
        shared_flag["stop"] = True
        root.destroy()

    tk.Button(root, text="Stop Blocking", command=stop_blocking,
              font=("Arial", 16), bg="gray", fg="white").pack(pady=10)

    update_label()
    root.mainloop()

def window1():
    root = tk.Tk()
    root.title("Window 1 - Blocking")
    label = tk.Label(root, text="Ready", font=("Arial", 20))
    label.pack(pady=20)

    manager = Manager()
    shared_flag = manager.dict()
    shared_flag["stop"] = False
    shared_flag["countdown"] = 0

    def start_blocking():
        shared_flag["stop"] = False
        p = Process(target=window2, args=(shared_flag,))
        p.start()

        # blocking langsung di Window 1 (freeze)
        for i in range(30, 0, -1):
            if shared_flag["stop"]:
                print("Blocking stopped early!")
                break
            shared_flag["countdown"] = i
            print(f"Countdown: {i} seconds remaining")
            time.sleep(1)
        else:
            shared_flag["countdown"] = 0
            print("Blocking finished!")

    tk.Button(root, text="Start Blocking", command=start_blocking).pack(pady=10)
    root.mainloop()

if __name__ == "__main__":
    window1()
