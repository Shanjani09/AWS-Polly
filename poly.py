import tkinter as tk
from tkinter import messagebox, ttk
import boto3

def getText():
    aws = boto3.session.Session(profile_name="default")  # Replace with your AWS profile
    client = aws.client(service_name='translate', region='us-east-1')  # Replace with your region
    converter = t.get("1.0", "end-1c").strip()  # Remove trailing newline
    try:
        if not converter:
            messagebox.showerror("Error", "Please enter text to translate.")
            return
        target_lang = lang_var.get()
        if target_lang == "Select Language":
            messagebox.showerror("Error", "Please select a target language.")
            return
        # Map display language to AWS language code
        lang_codes = {
            "Spanish": "es",
            "French": "fr",
            "German": "de",
            "Japanese": "ja",
            "Hindi": "hi"
        }
        target_lang_code = lang_codes.get(target_lang, "en")
        response = client.translate_text(
            Text=converter,
            SourceLanguageCode='en',
            TargetLanguageCode=target_lang_code
        )
        # Update result labels
        translated_text.set(f"Translated: {response.get('TranslatedText')}")
        source_lang.set(f"Source: {response.get('SourceLanguageCode')}")
        target_lang.set(f"Target: {response.get('TargetLanguageCode')}")
        print(response.get('TranslatedText'))  # Keep original print statements
        print(response.get('SourceLanguageCode'))
        print(response.get('TargetLanguageCode'))
    except Exception as e:
        messagebox.showerror("Error", f"Failed to translate: {str(e)}")

def clear_fields():
    """Clear the text input and result labels."""
    t.delete("1.0", "end")
    translated_text.set("")
    source_lang.set("")
    target_lang.set("")

def on_button_enter(event):
    """Change button style on hover."""
    translate_button.config(bg="#45a049", fg="white")

def on_button_leave(event):
    """Revert button style when hover ends."""
    translate_button.config(bg="#4CAF50", fg="white")

# Create Tkinter window
root = tk.Tk()
root.geometry("500x600")  # Larger window for modern look
root.title("Text to Voice Converter")
root.configure(bg="#2c3e50")  # Dark blue-gray background
root.resizable(True, True)  # Make window resizable

# Main frame with border
main_frame = tk.Frame(root, bg="#34495e", bd=5, relief="ridge")
main_frame.pack(pady=20, padx=20, fill="both", expand=True)

# Title label
title_label = tk.Label(
    main_frame,
    text="Text Translator",
    font=("Helvetica", 18, "bold"),
    bg="#34495e",
    fg="#ecf0f1"
)
title_label.pack(pady=10)

# Text input with scrollbar
text_frame = tk.Frame(main_frame, bg="#34495e")
text_frame.pack(pady=10, padx=10, fill="both")
t = tk.Text(
    text_frame,
    height=8,
    width=40,
    font=("Arial", 12),
    bg="#ecf0f1",
    fg="#2c3e50",
    insertbackground="black",
    wrap="word"
)
scrollbar = tk.Scrollbar(text_frame, orient="vertical", command=t.yview)
t.config(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
t.pack(side="left", fill="both", expand=True)

# Language selection dropdown
lang_var = tk.StringVar(root)
lang_var.set("Select Language")
languages = ["Select Language", "Spanish", "French", "German", "Japanese", "Hindi"]
lang_menu = ttk.Combobox(main_frame, textvariable=lang_var, values=languages, state="readonly", font=("Arial", 10))
lang_menu.pack(pady=10)

# Button frame for Translate and Clear buttons
button_frame = tk.Frame(main_frame, bg="#34495e")
button_frame.pack(pady=10)
translate_button = tk.Button(
    button_frame,
    text="Translate",
    command=getText,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    activeforeground="white",
    relief="flat",
    width=12
)
translate_button.pack(side="left", padx=5)
translate_button.bind("<Enter>", on_button_enter)
translate_button.bind("<Leave>", on_button_leave)
clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    font=("Arial", 12, "bold"),
    bg="#e74c3c",
    fg="white",
    activebackground="#c0392b",
    activeforeground="white",
    relief="flat",
    width=12
)
clear_button.pack(side="left", padx=5)

# Result display frame
result_frame = tk.Frame(main_frame, bg="#34495e", bd=3, relief="groove")
result_frame.pack(pady=10, padx=10, fill="x")
translated_text = tk.StringVar()
source_lang = tk.StringVar()
target_lang = tk.StringVar()
tk.Label(
    result_frame,
    textvariable=translated_text,
    font=("Arial", 11),
    bg="#34495e",
    fg="#ecf0f1",
    wraplength=400
).pack(pady=5)
tk.Label(
    result_frame,
    textvariable=source_lang,
    font=("Arial", 11),
    bg="#34495e",
    fg="#ecf0f1"
).pack(pady=5)
tk.Label(
    result_frame,
    textvariable=target_lang,
    font=("Arial", 11),
    bg="#34495e",
    fg="#ecf0f1"
).pack(pady=5)

# Start the Tkinter event loop
root.mainloop()