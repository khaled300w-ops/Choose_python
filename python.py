import tkinter as tk
from tkinter import messagebox
import random

def click():
    user_text = entry.get()
    
    # 1. صلحنا user_input لـ user_text
    if user_text.strip() == "":
        messagebox.showwarning("تنبيه", "دخل تاني الله يهديك")
        return

    words = user_text.split()
    
    # 2. صلحنا الشروط: لو عدد الكلمات أقل من 2، يطلع تحذير
    if len(words) < 2:
        messagebox.showwarning("تنبيه", "دخل كلمتين على الأقل")
    else:
        # 3. صلحنا المتغير من word لـ words
        chs = random.choice(words)
        messagebox.showinfo("اختيارات الكمبيوتر", f"الكمبيوتر اختار: {chs}")

root = tk.Tk()
root.title("اختبارات الكمبيوتر العشوائية")
root.geometry("450x350")
root.config(bg="#1e1e1e")

label = tk.Label(root, text="أهلاً بك في اختبارات الكمبيوتر العشوائية", bg="#1e1e1e", fg="#00ffcc", font=("Arial", 12))
label.pack(pady=18)

entry = tk.Entry(root, font=("Arial", 12), bg="#f1f1f1", relief="flat")
entry.pack(pady=23)

btn = tk.Button(root, text="جرب اهو", command=click)
btn.pack(pady=23)

root.mainloop()
