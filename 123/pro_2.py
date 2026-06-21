import tkinter as tk
from tkinter import messagebox
import random

# মূল উইন্ডো তৈরি
root = tk.Tk()
root.title("💥 বুদ্ধির খেলা: সংখ্যা অনুমান 💥")
root.geometry("450x450")
root.configure(bg="#0f172a") # আরও আকর্ষণীয় গাঢ় ডার্ক থিম
root.resizable(False, False) # উইন্ডো সাইজ ফিক্সড রাখা হলো

# গেমের জন্য র‍্যান্ডম সংখ্যা ও ভ্যারিয়েবল জেনারেট করা
secret_number = random.randint(1, 100)
attempts = 0

def check_guess():
    global attempts
    try:
        guess = int(entry.get())
        attempts += 1
        
        # সংখ্যার ব্যবধান বের করা (ক্লু দেওয়ার জন্য)
        difference = abs(guess - secret_number)
        
        if guess == secret_number:
            messagebox.showinfo("🎉 জয়ী হয়েছেন!", f"চমৎকার! তুমি {attempts} বারে সঠিক সংখ্যাটি ({secret_number}) অনুমান করতে পেরেছ!")
            reset_game()
            return
            
        # বড় বা ছোটর ক্লু তৈরি
        direction = "একটু বড় সংখ্যা" if guess < secret_number else "একটু ছোট সংখ্যা"
        
        # দূরত্বের ওপর ভিত্তি করে অতিরিক্ত ক্লু (🔥 / ❄️)
        if difference <= 5:
            hint = f"🔥 একদম কাছাকাছি! {direction} চেষ্টা করো।"
            color = "#f43f5e" # লালচে গোলাপী
        elif difference <= 15:
            hint = f"☀️ কাছাকাছি আছেন, {direction} দিন।"
            color = "#f59e0b" # কমলা
        else:
            hint = f"❄️ অনেক দূরে! {direction} দিন।"
            color = "#38bdf8" # হালকা নীল
            
        result_label.config(text=hint, fg=color)
        attempts_label.config(text=f"মোট চেষ্টা: {attempts}")
        
    except ValueError:
        result_label.config(text="⚠️ দয়া করে একটি সঠিক সংখ্যা লিখুন।", fg="#ef4444")
    
    entry.delete(0, tk.END)

def reset_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="নতুন খেলা শুরু হয়েছে! সংখ্যাটি অনুমান করো।", fg="#10b981")
    attempts_label.config(text="মোট চেষ্টা: 0")

# --- আকর্ষণীয় ইউজার ইন্টারফেস (Modern UI) ---

# টাইটেল কার্ড
title_frame = tk.Frame(root, bg="#1e293b", bd=2, relief="groove")
title_frame.pack(fill="x", padx=20, pady=20)

title_label = tk.Label(
    title_frame, 
    text="🧠 সংখ্যা অনুমান খেলা 🧠\n(১ থেকে ১০০ এর মধ্যে)", 
    font=("Arial", 14, "bold"), 
    bg="#1e293b", 
    fg="#f8fafc"
)
title_label.pack(pady=15)

# ইনপুট বক্স (এন্ট্রি)
entry = tk.Entry(
    root, 
    font=("Arial", 18, "bold"), 
    width=8, 
    justify="center", 
    bd=3, 
    bg="#1e293b", 
    fg="#ffffff", 
    insertbackground="white" # কার্সার কালার
)
entry.pack(pady=15)
entry.focus() # উইন্ডো ওপেন হলেই কার্সার এখানে থাকবে

# বাটন ডিজাইন (হোভার ইফেক্টসহ)
guess_button = tk.Button(
    root, 
    text="অনুমান করো 🚀", 
    font=("Arial", 12, "bold"), 
    bg="#4f46e5", 
    fg="#ffffff", 
    activebackground="#4338ca", 
    activeforeground="#ffffff", 
    width=15, 
    height=1, 
    bd=0, 
    cursor="hand2",
    command=check_guess
)
guess_button.pack(pady=10)

# ফলাফল এবং ক্লু লেবেল
result_label = tk.Label(
    root, 
    text="তোমার বুদ্ধি খাটিয়ে প্রথম সংখ্যাটি বসাও।", 
    font=("Arial", 11, "bold"), 
    bg="#0f172a", 
    fg="#94a3b8",
    wraplength=350
)
result_label.pack(pady=20)

# কতবার চেষ্টা করা হয়েছে তার ট্র্যাকার
attempts_label = tk.Label(
    root, 
    text="মোট চেষ্টা: 0", 
    font=("Arial", 10), 
    bg="#0f172a", 
    fg="#64748b"
)
attempts_label.pack(side="bottom", pady=15)

# গেম রান করা
root.mainloop()