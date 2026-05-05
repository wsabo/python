import tkinter as tk
from tkinter import filedialog
 
def open_file():
    filename = filedialog.askopenfilename(
        title="Выберите файл",
        filetypes=[("Все файлы", "*.*"),
                   ("Текстовые файлы", "*.txt"),
                   ("Python файлы", "*.py")]
    )
    if filename:
        label.config(text=f"Выбран файл:\n{filename}", fg="green")
    else:
        label.config(text="Файл не выбран", fg="red")
 
# Создаем основное окно
root = tk.Tk()
root.title("Выбор файла")
root.geometry("450x150")
 
# Кнопка для выбора файла
button = tk.Button(root, text="Открыть файл", command=open_file,
                    bg="#2196F3", fg="white", font=("Arial", 12),
                    padx=10, pady=5)
button.pack(pady=15)
 
# Метка для отображения выбранного пути
label = tk.Label(root, text="Файл не выбран",
                  font=("Arial", 10), fg="gray", wraplength=400)
label.pack(pady=5)
 
# Запускаем основной цикл
root.mainloop()
