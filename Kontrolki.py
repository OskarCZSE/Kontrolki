
import tkinter as tk

root = tk.Tk()
root.title("Kontrolki")
root.geometry("600x400")

def Konwersja():
    value = footEntry.get()

    footLabel.config(text = "Wynik: " + str(float(value) / 0.3408) + " stóp")

tk.Label(root, text="Wprowadź wartość(metry):").pack(anchor='w', padx=10, pady=5)
footEntry = tk.Entry(root)
footEntry.pack(anchor='w', padx=10, pady=5)

tk.Button(
   root, 
   text="Konwertuj na stopy", 
   command=Konwersja
).pack(anchor="w", padx=10, pady=5)

footLabel = tk.Label(root, text="Wynik: 0.0 stóp")
footLabel.pack(anchor='w', padx=10, pady=5)


root.mainloop()
        