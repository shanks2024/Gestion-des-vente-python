import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# =========================
# CONFIGURATION
# =========================
FICHIER_CSV = "ventes.csv"

# Création du fichier CSV si inexistant
if not os.path.exists(FICHIER_CSV):
    with open(FICHIER_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Produit", "Quantité", "Prix unitaire", "Prix total"])

# =========================
# FONCTIONS
# =========================
def enregistrer_vente():
    produit = entry_produit.get()
    quantite = entry_quantite.get()
    prix = entry_prix.get()

    if produit == "" or quantite == "" or prix == "":
        messagebox.showerror("Erreur", "Tous les champs sont obligatoires")
        return

    try:
        quantite = int(quantite)
        prix = float(prix)
    except ValueError:
        messagebox.showerror("Erreur", "Quantité et prix doivent être numériques")
        return

    total = quantite * prix

    with open(FICHIER_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([produit, quantite, prix, total])

    entry_produit.delete(0, tk.END)
    entry_quantite.delete(0, tk.END)
    entry_prix.delete(0, tk.END)

    charger_ventes()
    calculer_total()

def charger_ventes(filtre=None):
    # Vide le tableau
    for ligne in tableau.get_children():
        tableau.delete(ligne)

    # Charge les ventes
    with open(FICHIER_CSV, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # saute l'entête
        for row in reader:
            if filtre is None or filtre.lower() in row[0].lower():
                tableau.insert("", tk.END, values=row)

def calculer_total():
    total = 0
    with open(FICHIER_CSV, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            total += float(row[3])

    label_total.config(text=f"TOTAL JOURNALIER : {total:.2f} FCFA")

def supprimer_vente():
    selection = tableau.selection()

    if not selection:
        messagebox.showwarning("Attention", "Veuillez sélectionner une vente à supprimer")
        return

    confirmer = messagebox.askyesno(
        "Confirmation",
        "Voulez-vous vraiment supprimer cette vente ?"
    )

    if not confirmer:
        return

    valeurs = tableau.item(selection)["values"]

    # Lire toutes les ventes
    with open(FICHIER_CSV, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        ventes = list(reader)

    # Réécrire le fichier sans la vente supprimée
    with open(FICHIER_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for row in ventes:
            if row != list(map(str, valeurs)):
                writer.writerow(row)

    charger_ventes()
    calculer_total()

def filtrer():
    produit = entry_filtre.get()
    charger_ventes(produit)

def afficher_tout():
    entry_filtre.delete(0, tk.END)
    charger_ventes()

ddef apropos():
    messagebox.showinfo(
        "À propos",
        "=== À PROPOS DE L'APPLICATION ET DU DÉVELOPPEUR ===\n\n"
        "Application : Gestion des Ventes\n"
        "Version : 1.0\n"
        "Description :\n"
        "Cette application permet de gérer facilement les ventes quotidiennes d'un commerçant. "
        "Vous pouvez enregistrer des ventes, les afficher dans un tableau, filtrer par produit, "
        "supprimer des ventes et suivre le total journalier automatiquement.\n\n"
        "Développeur : AYINDE\n"
        "Étudiant en BTS Informatique Développeur d'Application\n"
        "Passionné par la programmation et le développement de solutions pratiques en Python.\n"
        "Technologies utilisées : Python, Tkinter, CSV\n\n"
        "Contact : koudousftk@gmail.com\n"
        "Merci d'utiliser cette application !"
    )


# =========================
# FENÊTRE PRINCIPALE
# =========================
fenetre = tk.Tk()
fenetre.title("Gestion des ventes")
fenetre.geometry("900x600")
fenetre.config(bg="#f2f2f2")

# =========================
# MENU
# =========================
menu = tk.Menu(fenetre)
fenetre.config(menu=menu)
menu.add_command(label="À propos", command=apropos)

# =========================
# TITRE
# =========================
tk.Label(
    fenetre,
    text="APPLICATION DE GESTION DES VENTES",
    bg="#f2f2f2",
    fg="#2c3e50",
    font=("Arial", 18, "bold")
).grid(row=0, column=0, columnspan=6, pady=15)

# =========================
# FORMULAIRE
# =========================
tk.Label(fenetre, text="Produit", bg="#f2f2f2").grid(row=1, column=0, padx=5)
entry_produit = tk.Entry(fenetre)
entry_produit.grid(row=1, column=1)

tk.Label(fenetre, text="Quantité", bg="#f2f2f2").grid(row=1, column=2, padx=5)
entry_quantite = tk.Entry(fenetre, width=10)
entry_quantite.grid(row=1, column=3)

tk.Label(fenetre, text="Prix unitaire", bg="#f2f2f2").grid(row=1, column=4, padx=5)
entry_prix = tk.Entry(fenetre, width=10)
entry_prix.grid(row=1, column=5)

tk.Button(
    fenetre,
    text="Enregistrer",
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    command=enregistrer_vente
).grid(row=2, column=5, pady=10)

# =========================
# FILTRE
# =========================
tk.Label(fenetre, text="Filtrer par produit", bg="#f2f2f2").grid(row=2, column=0)
entry_filtre = tk.Entry(fenetre)
entry_filtre.grid(row=2, column=1)

tk.Button(fenetre, text="Filtrer", command=filtrer).grid(row=2, column=2, padx=5)
tk.Button(fenetre, text="Afficher tout", command=afficher_tout).grid(row=2, column=3, padx=5)

# =========================
# TABLEAU
# =========================
colonnes = ("Produit", "Quantité", "Prix unitaire", "Prix total")
tableau = ttk.Treeview(fenetre, columns=colonnes, show="headings", height=12)

for col in colonnes:
    tableau.heading(col, text=col)
    tableau.column(col, anchor="center", width=150)

tableau.grid(row=3, column=0, columnspan=6, padx=20, pady=20)

# =========================
# BOUTON SUPPRIMER
# =========================
tk.Button(
    fenetre,
    text="Supprimer la vente sélectionnée",
    bg="#c0392b",
    fg="white",
    font=("Arial", 10, "bold"),
    command=supprimer_vente
).grid(row=4, column=0, columnspan=6, pady=10)

# =========================
# TOTAL
# =========================
label_total = tk.Label(
    fenetre,
    text="TOTAL JOURNALIER : 0 FCFA",
    bg="#f2f2f2",
    fg="#c0392b",
    font=("Arial", 14, "bold")
)
label_total.grid(row=5, column=0, columnspan=6, pady=10)

# =========================
# INITIALISATION
# =========================
charger_ventes()
calculer_total()

fenetre.mainloop()
