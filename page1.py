from tkinter import *
from tkinter import messagebox
from fonctions import *
livres = charger_livres()
fenetre = Tk()
fenetre.title("Gestion Bibliothèque")
fenetre.geometry("500x500")
fenetre.config(bg="#f0f0f0")

Label(fenetre, text="📚 Gestion Bibliothèque", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

frame_form = Frame(fenetre, bg="white", padx=20, pady=20)
frame_form.pack(pady=10)

Label(frame_form, text="Titre", bg="white").grid(row=0, column=0, pady=5)
entry_titre = Entry(frame_form)
entry_titre.grid(row=0, column=1)

Label(frame_form, text="Auteur", bg="white").grid(row=1, column=0, pady=5)
entry_auteur = Entry(frame_form)
entry_auteur.grid(row=1, column=1)

Label(frame_form, text="Année", bg="white").grid(row=2, column=0, pady=5)
entry_annee = Entry(frame_form)
entry_annee.grid(row=2, column=1)

listbox = Listbox(fenetre, width=60, height=10)
listbox.pack(pady=10)

def afficher_livres():
    listbox.delete(0, END)
    for livre in livres:
        texte = livre["titre"] + " - " + livre["auteur"] + " (" + livre["annee"] + ")"
        listbox.insert(END, texte)

def ajouter():
    livre = {
        "id": str(len(livres)+1),
        "titre": entry_titre.get(),
        "auteur": entry_auteur.get(),
        "annee": entry_annee.get()
    }

    if livre["titre"] == "":
        messagebox.showerror("Erreur", "Titre vide")
        return

    ajouter_livre(livres, livre)
    afficher_livres()

    entry_titre.delete(0, END)
    entry_auteur.delete(0, END)
    entry_annee.delete(0, END)

    messagebox.showinfo("Succès", "Livre ajouté")

def supprimer():
    try:
        index = listbox.curselection()[0]
        supprimer_livre(livres, index)
        afficher_livres()
    except:
        messagebox.showerror("Erreur", "Choisir un livre")

def rechercher():
    mot = entry_recherche.get().lower()
    listbox.delete(0, END)

    for livre in livres:
        if mot in livre["titre"].lower() or mot in livre["auteur"].lower():
            texte = livre["titre"] + " - " + livre["auteur"] + " (" + livre["annee"] + ")"
            listbox.insert(END, texte)

frame_btn = Frame(fenetre, bg="#f0f0f0")
frame_btn.pack()

Button(frame_btn, text="Ajouter", bg="#4CAF50", fg="white", width=12, command=ajouter).grid(row=0, column=0, padx=5)
Button(frame_btn, text="Supprimer", bg="#f44336", fg="white", width=12, command=supprimer).grid(row=0, column=1, padx=5)
Button(frame_btn, text="Afficher", bg="#2196F3", fg="white", width=12, command=afficher_livres).grid(row=0, column=2, padx=5)

frame_search = Frame(fenetre, bg="#f0f0f0")
frame_search.pack(pady=10)

entry_recherche = Entry(frame_search)
entry_recherche.grid(row=0, column=0, padx=5)

Button(frame_search, text="Rechercher", command=rechercher).grid(row=0, column=1)

menu = Menu(fenetre)
fenetre.config(menu=menu)

menu_fichier = Menu(menu, tearoff=0)
menu.add_cascade(label="Fichier", menu=menu_fichier)
menu_fichier.add_command(label="Afficher", command=afficher_livres)
menu_fichier.add_separator()
menu_fichier.add_command(label="Quitter", command=fenetre.quit)

menu_livres = Menu(menu, tearoff=0)
menu.add_cascade(label="Livres", menu=menu_livres)
menu_livres.add_command(label="Ajouter", command=ajouter)
menu_livres.add_command(label="Rechercher", command=rechercher)
menu_livres.add_command(label="Supprimer", command=supprimer)

afficher_livres()
fenetre.mainloop()