import sqlite3
from tkinter import *
from tkinter import messagebox
from docxtpl import DocxTemplate


def save_data():
    name = name_entry.get()
    surname = surname_entry.get()
    place = place_entry.get()
    cows = cows_entry.get()

    if not all([name, surname, place, cows]):
        messagebox.showerror("Input Error", "Please fill in all fields.")
        return

    # Save data to SQLite database
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS clients (name TEXT, surname TEXT, place TEXT, cows INTEGER)")
    cursor.execute("INSERT INTO clients (name, surname, place, cows) VALUES (?, ?, ?, ?)",
                   (name, surname, place, cows))
    conn.commit()
    conn.close()

    # Generate Word document
    doc = DocxTemplate("templates/form1.docx")
    context = {
        'name': name,
        'surname': surname,
        'place': place,
        'cows': cows
    }
    doc.render(context)
    doc.save(f"{name}_{surname}_vet_info.docx")

    messagebox.showinfo("Success", "Data saved and Word file generated.")







#GUI
root = Tk()
root.title("Vet Organizer")
root.geometry("400x300")

Label(root, text="Name:").pack()
name_entry = Entry(root)
name_entry.pack()

Label(root, text="Surname:").pack()
surname_entry = Entry(root)
surname_entry.pack()

Label(root, text="Place:").pack()
place_entry = Entry(root)
place_entry.pack()

Label(root, text="Number of Cows:").pack()
cows_entry = Entry(root)
cows_entry.pack()

Button(root, text="save and generate word file", command=save_data).pack(pady=10)

root.mainloop()
