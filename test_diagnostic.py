#!/usr/bin/env python3
"""
Version simplifiée pour diagnostic
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Test Diagnostic - Sauvegarde BDD")
root.geometry("700x800")

# Frame principale
main_frame = ttk.Frame(root, padding="10")
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

row = 0

# Titre
ttk.Label(main_frame, text="🗄️ Sauvegarde de Base de Données", 
         font=('Arial', 16, 'bold')).grid(row=row, column=0, columnspan=3, pady=10)
row += 1

# Séparateur
ttk.Separator(main_frame, orient='horizontal').grid(
    row=row, column=0, columnspan=3, sticky='ew', pady=10)
row += 1

# Section 1
frame1 = ttk.LabelFrame(main_frame, text="Section 1", padding="10")
frame1.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
ttk.Label(frame1, text="Contenu section 1").pack()
row += 1

# Section 2
frame2 = ttk.LabelFrame(main_frame, text="Section 2", padding="10")
frame2.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
ttk.Label(frame2, text="Contenu section 2").pack()
row += 1

# Section 3
frame3 = ttk.LabelFrame(main_frame, text="Section 3", padding="10")
frame3.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
ttk.Label(frame3, text="Contenu section 3").pack()
row += 1

# Section 4
frame4 = ttk.LabelFrame(main_frame, text="Section 4", padding="10")
frame4.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
ttk.Label(frame4, text="Contenu section 4").pack()
row += 1

# Section 5
frame5 = ttk.LabelFrame(main_frame, text="Section 5", padding="10")
frame5.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
ttk.Label(frame5, text="Contenu section 5").pack()
row += 1

print(f"Avant bouton - row = {row}")

# BOUTON - LA PARTIE IMPORTANTE
action_frame = ttk.Frame(main_frame)
action_frame.grid(row=row, column=0, columnspan=3, pady=20)
row += 1

print(f"Action frame à row = {row-1}")

backup_btn = tk.Button(action_frame, 
                       text="▶️  SAUVEGARDER MAINTENANT",
                       font=('Arial', 12, 'bold'),
                       bg='#4CAF50',
                       fg='white',
                       padx=30,
                       pady=15)
backup_btn.pack(side='left', padx=10)

print(f"Bouton créé et packé")

ttk.Button(action_frame, text="📋 Historique").pack(side='left', padx=10)

# Status
status = ttk.Label(main_frame, text="Prêt", foreground="green")
status.grid(row=row, column=0, columnspan=3, pady=5)
row += 1

# Progress
progress = ttk.Progressbar(main_frame, mode='indeterminate')
progress.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
row += 1

print(f"Fin - row = {row}")
print("\nSi le bouton vert n'est pas visible, c'est un problème de hauteur de fenêtre")
print("Essayez de redimensionner la fenêtre ou de scroller vers le bas")

root.mainloop()
