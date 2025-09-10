import tkinter as tk

def Add_Numbers():
    result.set(int(num1.get()) + int(num2.get()))

root = tk.Tk()
root.title("Simple Caluculator")

num1=tk.Entry(root)
num1.pack()

num2=tk.Entry(root)
num2.pack()

result = tk.StringVar()
tk.Label(root, textvariable=result).pack()

tk.Button(root, text="Add", command=Add_Numbers).pack()

root.mainloop()