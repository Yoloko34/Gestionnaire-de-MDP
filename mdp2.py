from tkinter import *
from tkinter import messagebox
import json
import string
from datetime import datetime
from random import choice, randint
import os

fichier_path = "coffre_mots_de_passe.json"
ADMIN_MDP = "Admin"  

#FONCTIONS

def sauvegarder_mdp(dico):
    with open(fichier_path, "w") as f:
        json.dump(dico, f, indent=4)

def charger_mdp():
    try:
        with open(fichier_path, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def generer_mdp():
    all_chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(choice(all_chars) for _ in range(randint(10, 16)))

def evaluer_force(mdp):
    score = 0
    nb_maj = sum(1 for c in mdp if c.isupper())
    nb_min = sum(1 for c in mdp if c.islower())
    nb_chiffres = sum(1 for c in mdp if c.isdigit())
    nb_spe = sum(1 for c in mdp if c in string.punctuation)

    score += 2 if nb_maj >= 3 else 1 if nb_maj >= 1 else 0
    score += 2 if nb_min >= 3 else 1 if nb_min >= 1 else 0
    score += 2 if nb_chiffres >= 3 else 1 if nb_chiffres >= 1 else 0
    score += 2 if nb_spe >= 2 else 1 if nb_spe >= 1 else 0
    score += 3 if len(mdp) >= 16 else 2 if len(mdp) >= 12 else 0

    if score > 9:
        return score, "Mot de passe EXCELLENT "
    elif score >= 7:
        return score, "Mot de passe BON "
    elif score >= 5:
        return score, "Mot de passe MOYEN "
    else:
        return score, "Mot de passe FAIBLE "

#INTERFACE

def ouvrir_fenetre_generation():
    f = Toplevel(root)
    f.title("Générer un mot de passe")
    f.geometry("400x200")

    Label(f, text="Plateforme :").pack()
    plateforme_entry = Entry(f)
    plateforme_entry.pack()

    password_var = StringVar()
    Entry(f, textvariable=password_var, font=("Arial", 14)).pack(pady=5)

    def generer():
        mdp = generer_mdp()
        password_var.set(mdp)

    def enregistrer():
        plat = plateforme_entry.get()
        mdp = password_var.get()
        if not plat or not mdp:
            messagebox.showwarning("Erreur", "Champs vides.")
            return
        dico = charger_mdp()
        dico[plat] = {"mdp": mdp, "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        sauvegarder_mdp(dico)
        messagebox.showinfo("Succès", f"Mdp enregistré pour {plat}")

    Button(f, text="Générer", command=generer).pack()
    Button(f, text="Enregistrer", command=enregistrer).pack()

def ouvrir_fenetre_evaluation():
    f = Toplevel(root)
    f.title("Évaluer un mot de passe")
    f.geometry("400x200")

    Label(f, text="Mot de passe :").pack()
    mdp_entry = Entry(f, font=("Arial", 14))
    mdp_entry.pack()

    result = Label(f, text="", font=("Arial", 12))
    result.pack(pady=10)

    def evaluer():
        mdp = mdp_entry.get()
        score, message = evaluer_force(mdp)
        result.config(text=f"{message} (score: {score}/11)")

    Button(f, text="Évaluer", command=evaluer).pack()

def ouvrir_fenetre_affichage():
    f = Toplevel(root)
    f.title("Voir les mots de passe")
    f.geometry("500x300")

    text = Text(f, font=("Arial", 12))
    text.pack(fill=BOTH, expand=YES)

    dico = charger_mdp()
    if not dico:
        text.insert(END, "Aucun mot de passe enregistré.")
    else:
        for plat, infos in dico.items():
            text.insert(END, f"{plat} -> {infos['mdp']} (le {infos['timestamp']})\n")

def ouvrir_fenetre_suppression():
    f = Toplevel(root)
    f.title("Supprimer un mot de passe")
    f.geometry("450x250")

    Label(f, text="Plateforme à supprimer :").pack()
    plat_entry = Entry(f)
    plat_entry.pack()

    def supprimer():
        plat = plat_entry.get()
        dico = charger_mdp()
        if plat in dico:
            del dico[plat]
            sauvegarder_mdp(dico)
            messagebox.showinfo("Supprimé", f"{plat} a été supprimé.")
        else:
            messagebox.showerror("Erreur", f"{plat} non trouvé.")

    Button(f, text="Supprimer", command=supprimer).pack()

# --------- Système d'identification ---------

def verifier_login():
    erreur = 0
    if entry_mdp.get() == ADMIN_MDP:
        login.destroy()
        lancer_interface_principale()
    else:
        messagebox.showerror("Erreur", "Mot de passe incorrect. Essaie encore.")
        erreur += 1
        if erreur == 1:
            messagebox.showerror("Erreur", "Fin de la tentative de connenxion")
            exit()

login = Tk()
login.title("Connexion Admin")
login.geometry("300x200")
login.configure(bg="white")

Label(login, text="Entrez le mot de passe admin :", bg="white").pack(pady=10)
entry_mdp = Entry(login, show="*", width=25)
entry_mdp.pack()

Button(login, text="Se connecter", command=verifier_login).pack(pady=10)

# --------- Interface principale après login ---------

def lancer_interface_principale():
    global root
    root = Tk()
    root.title("Gestionnaire de mots de passe")
    root.geometry("500x400")
    root.configure(bg='lightblue')

    menu_bar =Menu(root)
    file_perso = Menu(menu_bar,tearoff=0)
    file_menu = Menu(menu_bar, tearoff=0)
    file_menu.add_command(label="Nouveau", command=root.quit)
    file_menu.add_command(label="Quitter" , command=root.quit)
    """file_perso.add_commande(label="Personnaliser" , command=)"""
    
    menu_bar.add_cascade(label="Fichier" , menu=file_menu)
    """menu_bar.add_cascade(label="Personnalisation" , menu=file_perso)"""
    root.config(menu = menu_bar)

    Label(root, text="Menu principal", font=("Arial", 20), bg='lightblue').pack(pady=20)

    Button(root, text=" Générer un mot de passe", font=("Arial", 14), command=ouvrir_fenetre_generation).pack(pady=5)
    Button(root, text=" Évaluer un mot de passe", font=("Arial", 14), command=ouvrir_fenetre_evaluation).pack(pady=5)
    Button(root, text=" Voir les mots de passe", font=("Arial", 14), command=ouvrir_fenetre_affichage).pack(pady=5)
    Button(root, text=" Supprimer un mot de passe", font=("Arial", 14), command=ouvrir_fenetre_suppression).pack(pady=5)
    Button(root, text=" Quitter", font=("Arial", 14), command=root.quit).pack(pady=20)

    root.mainloop()

login.mainloop()
