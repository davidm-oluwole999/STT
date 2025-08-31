from tkinter import *
from tkinter import messagebox
from gtts import gTTS
import os

root = Tk()
root.geometry('400x400')
root.title('Text to Speech')
root.config(bg='darkslategrey')

def text2s():
    text = tts.get()
    lang = lang_entry.get()
    if not text.strip():
        messagebox.showwarning("Input Error", "Please enter some text!")
    elif not lang.strip():
        messagebox.showwarning("Language Error", "Please enter a language code (e.g. 'en', 'fr').")
    else:
        try:
            speech = gTTS(text=text, lang=lang)
            speech.save("speech.mp3")
            os.system("speech.mp3")
        except ValueError:
            messagebox.showerror("Language Error", f"'{lang}' is not a valid language code.")

Label(root, text='Enter the text you would like to convert to speech.', bg='darkslategrey', fg='white').pack(pady=10)
tts = Entry(root, width=50)
tts.pack(pady=10)

Label(root, text='Enter language code (e.g. en, fr, es):', bg='darkslategrey', fg='white').pack(pady=5)
lang_entry = Entry(root, width=20)
lang_entry.pack(pady=5)

Button(root, text='Generate Speech', command=text2s).pack(pady=20)

root.mainloop()