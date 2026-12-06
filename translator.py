import tkinter as tk
from tkinter import ttk

#YORUBA DICTIONARY
#ENGLISH DICTIONARY

yoruba_dictionary = {
    "Father": "Bàbá",
    "Mother": "Ìyá",
    "Water": "Omi",
    "Food": "Oúnjẹ",
    "House": "Ilé",
    "Child": "Ọmọ",
    "Friend": "Ọ̀rẹ́",
    "Love": "Ìfẹ́",
    "Happiness": "Ayọ̀",
    "Money": "Owó",
    "Book": "Ìwé",
    "School": "Ilé-ìwé",
    "Day": "Ọjọ́",
    "Night": "Òru",
    "Name": "Orúkọ",
    "Beauty": "Ẹwà",
    "Peace": "Àlàáfíà",
    "God": "Ọlọ́run",
    "Horse": "Ẹṣin",
    "Dog": "Ajá"
}

#IBIBIO DICTIONARY
#ENGLISH DICTIONARY

ibibio_dictionary = {
       "Father": "Étè",
       "Mother": "Ékà",
       "Water": "M̀mọ́n",
       "Food": "Udọn",
       "House": "Ùfọ̀k",
       "Child": "Eyen",
       "Friend": "Ùfàn",
       "Love": "Ùfọ̀n",
       "Happiness": "Idem",
       "Money": "Akụ̀",
       "Book": "Ìkọ̀",
       "School": "Ụkọ̀",
       "Day": "Ùsèn",
       "Night": "Ìkọ̀rọ̀",
       "Name": "Àfọ̀",
       "Beauty": "Ìfọ̀n",
       "Peace": "Ùkọ̀bọ̀",
       "God": "Àbàsì",
       "Horse": "Ịnyịnya",
       "Dog": "Nkịta"
}

#IGBO DICTIONARY
#ENGLISH DICTIONARY

igbo_dictionary = {
    "Father": "Nna",
    "Mother": "Nne",
    "Please": "Biko",
    "Food": "Nri",
    "House": "Ụlọ",
    "Child": "Nwa",
    "Friend": "Enyi",
    "Love": "Ịhụnanya",
    "Happiness": "Añụrị",
    "Money": "Ego",
    "Book": "Akwụkwọ",
    "School": "Ụlọ akwụkwọ",
    "Day": "Ụbọchị",
    "Night": "Abalị",
    "Name": "Aha",
    "Beauty": "Mma",
    "Peace": "Udo",
    "God": "Chukwu",
    "Horse": "Ịnyịnya",
    "Dog": "Nkịta"
}

#IGALA DICTIONARY
#ENGLISH DICTIONARY

igala_dictionary = {
                 "Father": "Atah",
                 "Mother": "Iye",
                 "Water": "Omi",
                 "Food": "Ujenwu", 
                 "House": "Unyi",
                 "Child": "Oma",
                 "Friend": "Onukwu",
                 "Love": "Ufedo",
                 "Happiness": "Edebo",
                 "Money": "Oko",
                 "Book": "Otakada",
                 "School": "Unyi Ukoche",
                 "Day": "Ojo",
                 "Night": "Ane",
                 "Name": "Odu",
                 "Beauty": "Unyo",
                 "Peace": "Uredo",
                 "God": "Ojo",
                 "Horse": "Anela",
                 "Dog": "Abija"
} 

#HAUSA_DICTIONARY
#ENGLISH_DICTIONARY

hausa_dictionary = {
    "Father": "Uba",
    "Mother": "Uwa",
    "Water": "Ruwa",
    "Food": "Abinci",
    "House": "Gida",
    "Child": "Yaro",
    "Friend": "Aboki",
    "Love": "Soyayya",
    "Happiness": "Farin ciki",
    "Money": "Kudi",
    "Book": "Littafi",
    "School": "Makaranta",
    "Day": "Rana",
    "Night": "Dare",
    "Name": "Suna",
    "Beauty": "Kyau",
    "Peace": "Zaman lafiya",
    "God": "Allah",
    "Horse": "Doki",
    "Dog": "Kare"
}

#ALL LANGUAGES

languages = {
    "Yoruba":yorub_dictionary,
    "Ibibio":ibibio_dictionary,
    "Igbo":igbo_dictionary,
    "Igala":igala_dictionary,
    "Hausa":hausa_dictionary,
}

#TRANSLATION FUNCTION

def translate_word():

    word =
word_entry.get().lower().strip()

   selected_language =
language_box.get()

if word == "":
    messagebox.showwarning(
        "input Error",
        "Please enter an English word",
    )
    return

if selected_language == "":
    messagebox.showwarning(
        "Language Error",
        "Please select a language,"
    )
    return

  dictionary =
language[selected_language]

  if word in dictionary:

      result_label.config(
          text=dictionary[word],
          fg="green"
      )
      
else:

    result_label.config(
        text="Word not found",
        fg="red"
    )

#CLEAR FUNCTION

def clear_text():

    word_entry.delete(0,tk.END)

    result_label.config(
        text="Translation appears here"
        fg="black"
    )

#CREATE MAIN WINDOW

window = tk.TK()

window.title("NAIJA TRANSLATOR")

window.geometry("500*500")

window.resizable(False,False)

window.config(bg="#e8f0e8")

#HEADING

title_label = tk.Label(
    window,
    text="NAIJA TRANSLATOR",
    font=("ARIAL",22,"bold"),
    bg="#e8f0e8",
    fg="darkgreen"
)

title_label.pack(pady=20)

#LANGUAGE SELECTION

language_label = tk.Label(
    window,
    text="Select Language",
    font=("Arial",13,"bold"),
    bg="#e8f0e8"
)

language_label.pack(pady=10)

language_box = ttk.Combobox(
    window,
    values=list(languages.keys()),
    font=("Arial",12),
    state="readonly",
    width=25
)

language_box.pack(pady=5)

#Default languages
languages_box.set("Yoruba")'

#INPUT SECTION

Input_label = tk.label(
    window,
    text="Enter an English Word:",
    font=("Arial",12),
    bg="#e8f0e8"
)

Input_label.pack(pady=10)

word_entry = tk.Entry(
    window,
    font=("Arial",12),
    width=30
)

word_entry.pack(pady=5)

#TRANSLATION RESULT

result_title = tk.label(
    window,
    text="Translated Word:",
    font=("Arial",12,"bold"),
    bg+"#e8f0e8"
)

result_title.pack(pady=15)

result_label = tk.Label(
    window,
    text="Translationappears here",
    font=("Arial",16,"bold"),
    bg="white",
    fg="balck"
    width=30,
    height=2
)

result_label.pack(pady=5)

#TRANSLATE BUTTON

translate_button = tk.Button(
    window,
    text="TRANSLATE",
    command=translate_word,
    font=("Arial",12,"bold"),
    bg="darkred",
    fg="white",
    width=20
)

translate_button.pack(pady=15)

#CLEAR BUTTON

clear_button = tk.Button(
    window,
    text="CLEAR"
    command=clear_text,
    font=("Arial",11),
    width=15
)

clear_button.pack(pady=5)

#RUN APPLICATION

window.mainloop()
