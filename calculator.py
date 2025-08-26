import tkinter as tk

root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, width=20, font=("Arial", 18), justify="right")
entry.grid(row=0, column=0, columnspan=4)

def click(symbol):
    entry.insert(tk.END, symbol)

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        entry.insert(tk.END, " = " + str(eval(entry.get())))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("+",4,2), ("=",4,3),
]

for (text,row,col) in buttons:
    action = equal if text=="=" else lambda x=text: click(x)
    tk.Button(root, text=text, width=5, height=2, command=action).grid(row=row, column=col)

tk.Button(root, text="C", width=20, height=2, command=clear).grid(row=5, column=0, columnspan=4)

root.mainloop()
