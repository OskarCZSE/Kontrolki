
import tkinter as tk

root = tk.Tk()
root.title("Formularz Rejestracyjny")
root.geometry("600x400")

def submit_form():
    imie = Imie.get()
    email = Email.get()
    wiek = Wiek.get()
    ksiazki = ksiazkivar.get()
    sport = sportvar.get()
    uwagi = Uwagi.get("1.0", "end-1c")

    print(imie)
    print(email)
    print(wiek)
    print(ksiazki)
    print(sport)
    print(uwagi)

Wiek = tk.IntVar()

tk.Label(root, text="Imię:").grid(row = 0, column = 0)
Imie = tk.Entry(root)
Imie.grid(row = 0, column = 1)
tk.Label(root, text="Email:").grid(row = 1, column = 0)
Email = tk.Entry(root)
Email.grid(row = 1, column = 1)
tk.Label(root, text="Wiek:").grid(row = 2, column = 0)

tk.Radiobutton(root, text="18-30", variable=Wiek, value=18).grid(row = 3, column = 0)
tk.Radiobutton(root, text="31-50", variable=Wiek, value=31).grid(row = 4, column = 0)
tk.Radiobutton(root, text="50+", variable=Wiek, value=50).grid(row = 5, column = 0)

tk.Label(root, text="Zainteresowania:").grid(row = 6, column = 0)

ksiazkivar = tk.IntVar()
sportvar = tk.IntVar()
Ksiazki = tk.Checkbutton(root, 
               text="Książki", 
               onvalue=1,
               variable=ksiazkivar,
               offvalue=0)
Ksiazki.grid(row = 7, column = 0)
Sport = tk.Checkbutton(root, 
               text="Sport", 
               onvalue=1,
               variable=sportvar,
               offvalue=0)
Sport.grid(row = 8, column = 0)

tk.Label(root, text="Uwagi:").grid(row = 9, column = 0)
Uwagi = tk.Text(root)
Uwagi.grid(row=10,column=0)


tk.Button(
   root, 
   text="Zarejestruj", 
   command=submit_form
).grid(row = 11, column = 0)



root.mainloop()
        