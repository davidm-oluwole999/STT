from tkinter import *
from tkinter import messagebox
from tkinter.filedialog import *
import speech_recognition as sr

root = Tk()
root.title('Speech to Text')
root.geometry('400x400')
root.config(bg= 'mistyrose')

Label(root, text= 'Voice Note', font= '30').pack(pady= 15)

Outputext= Text(root, width=40, height=20)
Outputext.pack(pady= 20)

def Trans_message():
    #Initiate Recogniser
    r= sr.Recognizer()

    #Mention the source( Microphone or File)
    with sr.Microphone() as source:
        print('Speak Now')
        voice= r.listen(source)
        try:
            text= r.recognize_google(voice)
        except:
            print(text)
            text= 'Sorry, please try again.'
        Outputext.delete(1.0, END)
        Outputext.insert(END, text)



save= Button(root, text= 'Save the data')
save.pack(pady= 20)

Translate= Button(root, text= 'Translate', command= Trans_message)
Translate.pack(pady= 20)



root.mainloop()