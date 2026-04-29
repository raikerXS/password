import random
import string
import json
import os
import tkinter as tk
from tkinter import messagebox

HISTORY_FILE = "history.json"


def generate_password():
    length = length_var.get()

    if length < 4 or length > 32:
        messagebox.showerror("Ошибка", "Длина должна быть от 4 до 32")
        return

    chars = ""
    if digits_var.get():
        chars += string.digits
    if letters_var.get():
        chars += string.ascii_letters
    if symbols_var.get():
        chars += string.punctuation

    if not chars:
        messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов")
        return

    password = ''.join(random.choice(chars) for _ in range(length))
    result_var.set(password)

    save_history(password)
    update_history()


def save_history(password):
    data = load_history()
    data.append(password)

    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def update_history():
    history_listbox.delete(0, tk.END)
    for item in load_history():
        history_listbox.insert(tk.END, item)


def clear_history():
    with open(HISTORY_FILE, "w") as f:
        json.dump([], f)
    update_history()


def copy_password():
    password = result_var.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Скопировано", "Пароль скопирован в буфер")


# ---------- GUI ----------

root = tk.Tk()
root.title("Генератор паролей")
root.geometry("400x500")


length_var = tk.IntVar(value=8)
digits_var = tk.BooleanVar(value=True)
letters_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)
result_var = tk.StringVar()


tk.Label(root, text="Длина пароля").pack()
tk.Scale(root, from_=4, to=32, orient=tk.HORIZONTAL, variable=length_var).pack()


tk.Checkbutton(root, text="Цифры", variable=digits_var).pack()
tk.Checkbutton(root, text="Буквы", variable=letters_var).pack()
tk.Checkbutton(root, text="Символы", variable=symbols_var).pack()


tk.Button(root, text="Сгенерировать", command=generate_password).pack(pady=5)
tk.Button(root, text="Скопировать", command=copy_password).pack(pady=5)
tk.Button(root, text="Очистить историю", command=clear_history).pack(pady=5)


tk.Label(root, text="Пароль:").pack()
tk.Entry(root, textvariable=result_var, width=30).pack()


tk.Label(root, text="История:").pack()
history_listbox = tk.Listbox(root, width=40, height=10)
history_listbox.pack()

update_history()

root.mainloop()