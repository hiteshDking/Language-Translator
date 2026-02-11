from tkinter import * # for gui task
from tkinter import ttk # ttk is a module to style tkinter
from googletrans import Translator, LANGUAGES # free and unlimited python library

root = Tk()
root.geometry('1100x320')
root.resizable(0, 0)
root['bg'] = 'skyblue'

root.title('Language translator by Hitesh')

# Title
Label(root, text="Language Translator",
      font=("arial", 12, "bold"),
      bg="skyblue").pack()

# Enter Text Label
Label(root, text="Enter Text",
      font=("arial", 12, "bold"),
      bg="skyblue").place(x=165, y=90)

# Input Text Box
Input_text = Text(root, height=5, width=60)
Input_text.place(x=30, y=130)

# Translated Text Label
Label(root, text="Translated Text",
      font=("arial", 12, "bold"),
      bg="skyblue").place(x=765, y=90)

# Output Text Box
output_text = Text(root, height=5, width=60)
output_text.place(x=630, y=130)

language = list(LANGUAGES.values())

dest_lang = ttk.Combobox(root, values=language,width=22)
dest_lang.place(x=360, y=210)
dest_lang.set('Choose Language')
def Translate():
    translator = Translator()
    translated = translator.translate(text=Input_text.get(1.0, END), dest=dest_lang.get())
    output_text.delete(1.0, END)
    output_text.insert(END, translated.text)

trans_btn = Button(root, text='Translate',font= 'arial 12 bold', pady=5,command=Translate,bg='orange',activebackground='green')
trans_btn.place(x=480, y=250) 
root.mainloop()
