#!/usr/bin/env python3
"""
Test minimal de l'interface
"""

import tkinter as tk
from tkinter import ttk, messagebox

def test_button():
    messagebox.showinfo("Test", "Le bouton fonctionne parfaitement !")

# Créer la fenêtre
root = tk.Tk()
root.title("Test Bouton Sauvegarde")
root.geometry("500x300")

# Style
style = ttk.Style()
style.configure('Big.TButton', font=('Arial', 11, 'bold'), padding=10)

# Frame principale
main_frame = ttk.Frame(root, padding="20")
main_frame.pack(fill='both', expand=True)

# Titre
ttk.Label(main_frame, text="Test de l'interface", 
         font=('Arial', 14, 'bold')).pack(pady=20)

# Bouton de test - VERSION 1
btn1 = ttk.Button(main_frame, text="Version 1 : Bouton normal", 
                  command=test_button)
btn1.pack(pady=10, ipadx=20, ipady=10)

# Bouton de test - VERSION 2 avec style
btn2 = ttk.Button(main_frame, text="▶️  SAUVEGARDER MAINTENANT", 
                  command=test_button, style='Big.TButton')
btn2.pack(pady=10)

# Bouton de test - VERSION 3 en tk.Button
btn3 = tk.Button(main_frame, text="Version 3 : Bouton tk classique", 
                 command=test_button, font=('Arial', 11, 'bold'),
                 bg='#4CAF50', fg='white', padx=20, pady=10)
btn3.pack(pady=10)

ttk.Label(main_frame, text="Les 3 boutons ci-dessus doivent être visibles", 
         foreground='blue').pack(pady=20)

root.mainloop()
