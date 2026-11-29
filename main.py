import tkinter as tk
root = tk.Tk()

clicks = 0
time_left = 10

def results():
    global clicks, results_btn, time_left
    if time_left > 0:
        time_left -= 1
        root.after(1000, results)
        results_btn.config(text=f"{time_left}")
    else:
        result = clicks / 10
        results_btn.config(text=f"{result}")

def rr():
    results()


def test():
    global clicks, results_btn
    clicks += 1

CPS_btn = tk.Button(root, text="TEST HERE", command=test,padx=10, pady=20)
results_btn = tk.Button(root,text="CLICK TO START",padx=10, pady=20, command=rr)

results_btn.pack()
CPS_btn.pack()

root.mainloop()
