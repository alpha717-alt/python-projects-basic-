
import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x350")
root.configure(bg="#202124")

entry = tk.Entry(root, font=("Arial", 20), justify="right",
                 bg="#303134", fg="white")
entry.pack(fill="x", padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, str(result))
    except:
        clear()
        entry.insert(0, "Error")

buttons = ["7","8","9","/","4","5","6","*",
           "1","2","3","-","C","0","=","+"]

frame = tk.Frame(root, bg="#202124")
frame.pack()

for i, b in enumerate(buttons):
    if b == "=":
        cmd = calculate
    elif b == "C":
        cmd = clear
    else:
        cmd = lambda x=b: click(x)

    tk.Button(frame, text=b, width=6, height=2,
              bg="#3c4043", fg="white",
              activebackground="#5f6368",
              command=cmd).grid(row=i//4, column=i%4, padx=3, pady=3)

root.mainloop()
