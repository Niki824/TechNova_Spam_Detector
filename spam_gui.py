import tkinter as tk
from tkinter import messagebox

from spam_detector import predict_spam

def check_message():
    message = text_box.get("1.0", tk.END).strip()

    if not message:
        messagebox.showwarning(
            "Warning",
            "Please enter a message."
        )
        return

    result = predict_spam(message)

    result_label.config(
        text=f"Prediction: {result.upper()}"
    )

# Window
root = tk.Tk()
root.title("Spam Email Detector")
root.geometry("500x350")

title = tk.Label(
    root,
    text="Spam Email Detector",
    font=("Arial", 16, "bold")
)

title.pack(pady=10)

text_box = tk.Text(
    root,
    height=8,
    width=50
)

text_box.pack(pady=10)

check_button = tk.Button(
    root,
    text="Check Message",
    command=check_message
)

check_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="Prediction:",
    font=("Arial", 14)
)

result_label.pack(pady=10)

root.mainloop()