import tkinter as tk

r = tk.Tk()
r.title("Age Calculator App")
r.geometry("400x400")

e1 = tk.Entry(r)
e2 = tk.Entry(r)
e3 = tk.Entry(r)

tk.Label(r, text="Principal").grid(row=0, column=0)
e1.grid(row=0, column=1)

tk.Label(r, text="Time").grid(row=1, column=0)
e2.grid(row=1, column=1)

tk.Label(r, text="Rate").grid(row=2, column=0)
e3.grid(row=2, column=1)

l1 = tk.Label(r, text="")
l2 = tk.Label(r, text="")

l1.grid(row=4, columnspan=2)
l2.grid(row=5, columnspan=2)

def c():
    p = float(e1.get())
    t = float(e2.get())
    rt = float(e3.get())
    si = p * t * rt / 100
    ci = p * ((1 + rt / 100) ** t) - p
    l1.config(text="SI: " + str(round(si, 2)))
    l2.config(text="CI: " + str(round(ci, 2)))

tk.Button(r, text="Calculate", command=c).grid(row=3, columnspan=2)

r.mainloop()