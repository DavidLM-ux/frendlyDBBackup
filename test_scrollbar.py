#!/usr/bin/env python3
"""
Test canvas avec scrollbar
"""

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Test Scrollbar")
root.geometry("400x400")

# Canvas avec scrollbar
canvas = tk.Canvas(root, highlightthickness=0)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = ttk.Frame(canvas, padding="10")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Mousewheel
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")
canvas.bind_all("<MouseWheel>", _on_mousewheel)

# Ajouter beaucoup de contenu
for i in range(20):
    frame = ttk.LabelFrame(scrollable_frame, text=f"Section {i+1}", padding="10")
    frame.pack(fill='x', pady=5)
    ttk.Label(frame, text=f"Contenu de la section {i+1}").pack()

# BOUTON IMPORTANT EN BAS
action_frame = ttk.Frame(scrollable_frame)
action_frame.pack(pady=20)

big_button = tk.Button(action_frame,
                       text="▶️  GROS BOUTON VERT",
                       font=('Arial', 14, 'bold'),
                       bg='#4CAF50',
                       fg='white',
                       padx=40,
                       pady=20)
big_button.pack()

print("✓ Interface créée avec 20 sections + bouton vert")
print("→ Utilisez la molette pour scroller vers le bas")
print("→ Le gros bouton vert doit être visible en bas")

root.mainloop()
