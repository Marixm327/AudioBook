from tkinter import *

import tkinter.messagebox as mb

 

from path import Path

from PyPDF4.pdf import PdfFileReader as PDFreader, PdfFileWriter as PDFwriter

import pyttsx3

import os

 

# Initializing the GUI window

class Window(Tk):

    def __init__(self):

        super(Window, self).__init__()

        self.title("AUDIOBOOK")

        self.geometry('400x250')

        self.resizable(0, 0)

        self.config(bg='#F9EBEA')

 

        Label(self, text='AUDIOBOOK', wraplength=400,

              bg='#F9EBEA', font=("Times New Roman Bold", 20)).place(x=120, y=0)

 

        Button(self, text="Convert PDF to Audio", font=("Arial Bold", 15), bg='#95A5A6',

               command=self.pdf_to_audio, width=25).place(x=50, y=80)

 

       

 

    def pdf_to_audio(self):

        pta = Toplevel(self)

        pta.title('Convert PDF to Audio')

        pta.geometry('500x500')

        pta.resizable(0, 0)

        pta.config(bg='#F9EBEA')
       
     

 

        Label(pta, text='Convert PDF to Audio', font=('Times New Roman Bold', 15), bg='#F9EBEA').place(relx=0.3, y=0)

 

        Label(pta, text='Enter the PDF file location (with extension): ', bg='#F9EBEA', font=('Arial Bold', 11)).place(x=10, y=60)

        filename = Entry(pta, width=32, font=('Arial', 11))

        filename.place(x=10, y=90)

 

        Label(pta, text='Enter the page to read from the PDF: ', bg='#F9EBEA',

              font=("Arial Bold", 11)).place(x=10, y=140)

        page = Entry(pta, width=15, font=('Arial', 11))

        page.place(x=10, y=170)
       
       
       
        Button(pta, text='Speak the text', font=('Arial Bold', 12), bg='#95A5A6', width=20,

               command=lambda: self.speak_text(filename.get(), page.get())).place(x=125, y=370)

 

   

 

    @staticmethod

    def speak_text(filename, page,):

        if not filename or not page:

            mb.showerror('Missing field!', 'Please check your responses, because one of the fields is missing')

            return

 

        reader = PDFreader(filename)

        engine = pyttsx3.init()

 

        with Path(filename).open('rb'):
       
            page_to_read = reader.getPage(int(page)-1)

            text = page_to_read.extractText()

 

            engine.say(text)

            engine.runAndWait()

 
   
# Finalizing the GUI window

app = Window()

 

app.update()

app.mainloop()