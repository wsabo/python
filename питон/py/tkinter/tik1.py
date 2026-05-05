import tkinter as tk

def alegere():
    alegere = var.get()
    label.config(text=f"Ai ales opțiunea {alegere}")

# Crearea ferestrei principale
root = tk.Tk()

# Crearea unei variabile de tip IntVar
var = tk.IntVar()

# Crearea butoanelor radio
radio1 = tk.Radiobutton(root, text="Opțiunea 1", variable=var, value=1, command=alegere)
radio2 = tk.Radiobutton(root, text="Opțiunea 2", variable=var, value=2, command=alegere)

radio1.pack()
radio2.pack()

# Crearea unui label pentru afișarea selecției
label = tk.Label(root, text="Alege o opțiune.")
label.pack()

# Rularea aplicației
root.mainloop()
