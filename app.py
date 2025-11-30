import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
from langdetect import detect
# Language mapping
language_map = {
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "English": "en"
}

def translate_text():
    input_text = text_input.get("1.0", tk.END).strip()
    target_lang = lang_choice.get()

    if not input_text:
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, "Please enter some text to translate.")
        return

    try:
        # Detect input language
        detected_lang = detect(input_text)
        label_detected.config(text=f"Detected Language: {detected_lang}")

        # Translate using deep-translator
        translated = GoogleTranslator(source='auto', target=target_lang).translate(input_text)
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, translated)
    except Exception as e:
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, f"Error: {str(e)}")

# GUI setup
root = tk.Tk()
root.title("🌍 Language Translator")
root.geometry("500x450")
root.configure(bg="#f4f6f8")

ttk.Label(root, text="Enter text to translate:", background="#f4f6f8").pack(pady=5)
text_input = tk.Text(root, height=5, width=60)
text_input.pack()

ttk.Label(root, text="Select target language:", background="#f4f6f8").pack(pady=5)
lang_choice = ttk.Combobox(root, values=["hi", "fr", "es", "de", "ja", "en"])
lang_choice.set("hi")
lang_choice.pack()

ttk.Button(root, text="Translate", command=translate_text).pack(pady=10)

label_detected = ttk.Label(root, text="", background="#f4f6f8", font=("Arial", 10, "italic"))
label_detected.pack()

ttk.Label(root, text="Translated text:", background="#f4f6f8").pack(pady=5)
text_output = tk.Text(root, height=5, width=60)
text_output.pack()

root.mainloop()


"""from deep_translator import GoogleTranslator

# Input text and target language
text = "Bonjour tout le monde"
target = "en"  # English

# Translate
translated = GoogleTranslator(source='auto', target=target).translate(text)
print(f"Translated text: {translated}")"""
