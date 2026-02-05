#!/usr/bin/env python3
"""
DB Backup Tool - Outil de sauvegarde de bases de données
Interface graphique simple pour utilisateurs non-techniciens
Auteur: David - Cyberini
License: GPL v3
"""

import os
import sys
import json
import subprocess
import gzip
import shutil
from datetime import datetime, timedelta
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading

class DBBackupTool:
    """Application principale de sauvegarde de bases de données"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sauvegarde de Base de Données")
        self.root.geometry("700x800")  # Augmenté de 750 à 800
        self.root.resizable(False, False)
        
        # Configuration des styles
        style = ttk.Style()
        style.configure('Big.TButton', font=('Arial', 11, 'bold'), padding=10)
        
        # Chemins
        self.app_dir = Path(__file__).parent
        self.profiles_dir = self.app_dir / "profiles"
        self.logs_dir = self.app_dir / "logs"
        self.profiles_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
        
        # Variables
        self.sgbd_var = tk.StringVar(value="MySQL/MariaDB")
        self.db_name_var = tk.StringVar()
        self.db_user_var = tk.StringVar()
        self.db_pass_var = tk.StringVar()
        self.db_host_var = tk.StringVar(value="localhost")
        self.db_port_var = tk.StringVar(value="3306")
        self.backup_dir_var = tk.StringVar()
        self.rotation_enabled_var = tk.BooleanVar(value=False)
        self.rotation_period_var = tk.StringVar(value="1 mois")
        self.custom_days_var = tk.StringVar()
        self.compress_var = tk.BooleanVar(value=True)
        self.auto_backup_var = tk.BooleanVar(value=False)
        self.cron_schedule_var = tk.StringVar(value="Quotidien (2h00)")
        self.profile_name_var = tk.StringVar()
        
        self.setup_ui()
        self.load_last_config()
    
    def setup_ui(self):
        """Construction de l'interface graphique"""
        
        # Créer un canvas avec scrollbar pour permettre le défilement
        canvas = tk.Canvas(self.root, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, padding="10")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas et scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel pour scroll avec la souris
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Utiliser scrollable_frame au lieu de main_frame
        main_frame = scrollable_frame
        
        row = 0
        
        # Titre
        title_label = ttk.Label(main_frame, text="🗄️ Sauvegarde de Base de Données", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=row, column=0, columnspan=3, pady=10)
        row += 1
        
        # Séparateur
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=row, column=0, columnspan=3, sticky='ew', pady=10)
        row += 1
        
        # === PROFILS ===
        profile_frame = ttk.LabelFrame(main_frame, text="💾 Profil de sauvegarde", padding="10")
        profile_frame.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
        row += 1
        
        ttk.Label(profile_frame, text="Nom du profil:").grid(row=0, column=0, sticky='w', padx=5)
        profile_entry = ttk.Entry(profile_frame, textvariable=self.profile_name_var, width=30)
        profile_entry.grid(row=0, column=1, padx=5)
        
        ttk.Button(profile_frame, text="Charger", command=self.load_profile).grid(
            row=0, column=2, padx=5)
        ttk.Button(profile_frame, text="Enregistrer", command=self.save_profile).grid(
            row=0, column=3, padx=5)
        
        # === CONNEXION BDD ===
        conn_frame = ttk.LabelFrame(main_frame, text="🔌 Connexion à la base de données", padding="10")
        conn_frame.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
        row += 1
        
        # SGBD
        ttk.Label(conn_frame, text="Type de base:").grid(row=0, column=0, sticky='w', padx=5, pady=3)
        sgbd_combo = ttk.Combobox(conn_frame, textvariable=self.sgbd_var, 
                                  values=["MySQL/MariaDB", "PostgreSQL"], state="readonly", width=25)
        sgbd_combo.grid(row=0, column=1, sticky='w', padx=5, pady=3)
        sgbd_combo.bind('<<ComboboxSelected>>', self.on_sgbd_change)
        
        # Nom de la base
        ttk.Label(conn_frame, text="Nom de la base:").grid(row=1, column=0, sticky='w', padx=5, pady=3)
        ttk.Entry(conn_frame, textvariable=self.db_name_var, width=28).grid(
            row=1, column=1, sticky='w', padx=5, pady=3)
        
        # Hôte
        ttk.Label(conn_frame, text="Hôte:").grid(row=2, column=0, sticky='w', padx=5, pady=3)
        host_frame = ttk.Frame(conn_frame)
        host_frame.grid(row=2, column=1, sticky='w', padx=5, pady=3)
        ttk.Entry(host_frame, textvariable=self.db_host_var, width=18).pack(side='left', padx=(0,5))
        ttk.Label(host_frame, text="Port:").pack(side='left', padx=5)
        ttk.Entry(host_frame, textvariable=self.db_port_var, width=6).pack(side='left')
        
        # Utilisateur
        ttk.Label(conn_frame, text="Utilisateur:").grid(row=3, column=0, sticky='w', padx=5, pady=3)
        ttk.Entry(conn_frame, textvariable=self.db_user_var, width=28).grid(
            row=3, column=1, sticky='w', padx=5, pady=3)
        
        # Mot de passe
        ttk.Label(conn_frame, text="Mot de passe:").grid(row=4, column=0, sticky='w', padx=5, pady=3)
        ttk.Entry(conn_frame, textvariable=self.db_pass_var, show="*", width=28).grid(
            row=4, column=1, sticky='w', padx=5, pady=3)
        
        # Bouton test connexion
        test_btn = ttk.Button(conn_frame, text="🔍 Tester la connexion", command=self.test_connection)
        test_btn.grid(row=5, column=0, columnspan=2, pady=10)
        
        # === DESTINATION ===
        dest_frame = ttk.LabelFrame(main_frame, text="📁 Destination de la sauvegarde", padding="10")
        dest_frame.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
        row += 1
        
        ttk.Label(dest_frame, text="Dossier:").grid(row=0, column=0, sticky='w', padx=5, pady=3)
        ttk.Entry(dest_frame, textvariable=self.backup_dir_var, width=40).grid(
            row=0, column=1, sticky='w', padx=5, pady=3)
        ttk.Button(dest_frame, text="Parcourir...", command=self.browse_directory).grid(
            row=0, column=2, padx=5, pady=3)
        
        # Compression
        ttk.Checkbutton(dest_frame, text="✓ Compresser la sauvegarde (recommandé)", 
                       variable=self.compress_var).grid(row=1, column=0, columnspan=3, sticky='w', padx=5, pady=5)
        
        # === ROTATION ===
        rotation_frame = ttk.LabelFrame(main_frame, text="🔄 Rotation des sauvegardes", padding="10")
        rotation_frame.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
        row += 1
        
        ttk.Checkbutton(rotation_frame, text="Activer la rotation automatique des anciennes sauvegardes", 
                       variable=self.rotation_enabled_var, command=self.toggle_rotation).grid(
            row=0, column=0, columnspan=3, sticky='w', padx=5, pady=5)
        
        ttk.Label(rotation_frame, text="Conserver les sauvegardes de:").grid(
            row=1, column=0, sticky='w', padx=5, pady=3)
        
        self.rotation_combo = ttk.Combobox(rotation_frame, textvariable=self.rotation_period_var,
                                          values=["1 semaine", "2 semaines", "3 semaines", "1 mois", 
                                                 "2 mois", "3 mois", "Personnalisé"], 
                                          state="readonly", width=20)
        self.rotation_combo.grid(row=1, column=1, sticky='w', padx=5, pady=3)
        self.rotation_combo.bind('<<ComboboxSelected>>', self.on_rotation_change)
        self.rotation_combo.configure(state='disabled')
        
        # Jours personnalisés
        self.custom_frame = ttk.Frame(rotation_frame)
        self.custom_frame.grid(row=2, column=0, columnspan=3, sticky='w', padx=5, pady=3)
        ttk.Label(self.custom_frame, text="Nombre de jours:").pack(side='left', padx=5)
        self.custom_entry = ttk.Entry(self.custom_frame, textvariable=self.custom_days_var, width=10)
        self.custom_entry.pack(side='left', padx=5)
        self.custom_frame.grid_remove()
        
        # === AUTOMATISATION ===
        auto_frame = ttk.LabelFrame(main_frame, text="⏰ Automatisation", padding="10")
        auto_frame.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
        row += 1
        
        ttk.Checkbutton(auto_frame, text="Programmer des sauvegardes automatiques", 
                       variable=self.auto_backup_var, command=self.toggle_automation).grid(
            row=0, column=0, columnspan=3, sticky='w', padx=5, pady=5)
        
        ttk.Label(auto_frame, text="Fréquence:").grid(row=1, column=0, sticky='w', padx=5, pady=3)
        self.cron_combo = ttk.Combobox(auto_frame, textvariable=self.cron_schedule_var,
                                      values=["Quotidien (2h00)", "Quotidien (3h00)", 
                                             "Tous les 2 jours (2h00)", "Hebdomadaire (dimanche 2h00)",
                                             "Mensuel (1er du mois 2h00)"],
                                      state="readonly", width=30)
        self.cron_combo.grid(row=1, column=1, sticky='w', padx=5, pady=3)
        self.cron_combo.configure(state='disabled')
        
        # === ACTIONS ===
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=row, column=0, columnspan=3, pady=20)
        row += 1
        
        # Bouton principal de sauvegarde - Version tk.Button pour meilleure visibilité
        self.backup_btn = tk.Button(action_frame, 
                                     text="▶️  SAUVEGARDER MAINTENANT",
                                     command=self.run_backup,
                                     font=('Arial', 12, 'bold'),
                                     bg='#4CAF50',  # Vert
                                     fg='white',
                                     activebackground='#45a049',
                                     activeforeground='white',
                                     padx=30,
                                     pady=15,
                                     cursor='hand2',
                                     relief='raised',
                                     borderwidth=3)
        self.backup_btn.pack(side='left', padx=10)
        
        ttk.Button(action_frame, text="📋 Voir l'historique", command=self.show_logs).pack(
            side='left', padx=10)
        
        # === STATUS ===
        self.status_label = ttk.Label(main_frame, text="Prêt", foreground="green")
        self.status_label.grid(row=row, column=0, columnspan=3, pady=5)
        row += 1
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=row, column=0, columnspan=3, sticky='ew', pady=5)
        row += 1
    
    def on_sgbd_change(self, event=None):
        """Changement du port par défaut selon le SGBD"""
        if self.sgbd_var.get() == "PostgreSQL":
            self.db_port_var.set("5432")
        else:
            self.db_port_var.set("3306")
    
    def toggle_rotation(self):
        """Activer/désactiver les options de rotation"""
        if self.rotation_enabled_var.get():
            self.rotation_combo.configure(state='readonly')
        else:
            self.rotation_combo.configure(state='disabled')
            self.custom_frame.grid_remove()
    
    def on_rotation_change(self, event=None):
        """Afficher le champ personnalisé si nécessaire"""
        if self.rotation_period_var.get() == "Personnalisé":
            self.custom_frame.grid()
        else:
            self.custom_frame.grid_remove()
    
    def toggle_automation(self):
        """Activer/désactiver les options d'automatisation"""
        if self.auto_backup_var.get():
            self.cron_combo.configure(state='readonly')
        else:
            self.cron_combo.configure(state='disabled')
    
    def browse_directory(self):
        """Parcourir pour choisir un dossier"""
        directory = filedialog.askdirectory(title="Choisir le dossier de sauvegarde")
        if directory:
            self.backup_dir_var.set(directory)
    
    def test_connection(self):
        """Tester la connexion à la base de données"""
        if not self.validate_connection_params():
            return
        
        self.status_label.config(text="Test de connexion...", foreground="orange")
        self.root.update()
        
        try:
            sgbd = self.sgbd_var.get()
            
            if sgbd == "MySQL/MariaDB":
                cmd = [
                    'mysql',
                    f'-h{self.db_host_var.get()}',
                    f'-P{self.db_port_var.get()}',
                    f'-u{self.db_user_var.get()}',
                    f'-p{self.db_pass_var.get()}',
                    '-e', 'SELECT 1'
                ]
            else:  # PostgreSQL
                env = os.environ.copy()
                env['PGPASSWORD'] = self.db_pass_var.get()
                cmd = [
                    'psql',
                    f'-h{self.db_host_var.get()}',
                    f'-p{self.db_port_var.get()}',
                    f'-U{self.db_user_var.get()}',
                    '-d', self.db_name_var.get(),
                    '-c', 'SELECT 1'
                ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                                   env=env if sgbd == "PostgreSQL" else None)
            
            if result.returncode == 0:
                messagebox.showinfo("✓ Succès", 
                                  "Connexion réussie à la base de données !")
                self.status_label.config(text="Connexion réussie ✓", foreground="green")
            else:
                messagebox.showerror("✗ Erreur", 
                                   f"Échec de la connexion:\n{result.stderr}")
                self.status_label.config(text="Échec de la connexion", foreground="red")
        
        except FileNotFoundError:
            messagebox.showerror("✗ Erreur", 
                               f"Le client {sgbd} n'est pas installé sur ce système.")
            self.status_label.config(text="Client non installé", foreground="red")
        except subprocess.TimeoutExpired:
            messagebox.showerror("✗ Erreur", "Délai de connexion dépassé.")
            self.status_label.config(text="Timeout", foreground="red")
        except Exception as e:
            messagebox.showerror("✗ Erreur", f"Erreur: {str(e)}")
            self.status_label.config(text="Erreur", foreground="red")
    
    def validate_connection_params(self):
        """Valider les paramètres de connexion"""
        if not self.db_name_var.get():
            messagebox.showerror("Erreur", "Veuillez entrer le nom de la base de données")
            return False
        if not self.db_user_var.get():
            messagebox.showerror("Erreur", "Veuillez entrer l'utilisateur")
            return False
        if not self.db_pass_var.get():
            messagebox.showerror("Erreur", "Veuillez entrer le mot de passe")
            return False
        return True
    
    def validate_backup_params(self):
        """Valider les paramètres de sauvegarde"""
        if not self.validate_connection_params():
            return False
        if not self.backup_dir_var.get():
            messagebox.showerror("Erreur", "Veuillez choisir un dossier de destination")
            return False
        if not os.path.isdir(self.backup_dir_var.get()):
            messagebox.showerror("Erreur", "Le dossier de destination n'existe pas")
            return False
        return True
    
    def run_backup(self):
        """Lancer la sauvegarde dans un thread séparé"""
        if not self.validate_backup_params():
            return
        
        # Désactiver le bouton pendant la sauvegarde
        self.backup_btn.configure(state='disabled', bg='#CCCCCC')
        self.progress.start()
        self.status_label.config(text="Sauvegarde en cours...", foreground="orange")
        
        # Lancer dans un thread
        thread = threading.Thread(target=self.perform_backup)
        thread.start()
    
    def perform_backup(self):
        """Effectuer la sauvegarde réelle"""
        try:
            sgbd = self.sgbd_var.get()
            db_name = self.db_name_var.get()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Nom du fichier
            base_filename = f"backup_{db_name}_{timestamp}.sql"
            backup_path = Path(self.backup_dir_var.get()) / base_filename
            
            # Commande de dump
            if sgbd == "MySQL/MariaDB":
                cmd = [
                    'mysqldump',
                    f'-h{self.db_host_var.get()}',
                    f'-P{self.db_port_var.get()}',
                    f'-u{self.db_user_var.get()}',
                    f'-p{self.db_pass_var.get()}',
                    '--single-transaction',
                    '--routines',
                    '--triggers',
                    db_name
                ]
            else:  # PostgreSQL
                env = os.environ.copy()
                env['PGPASSWORD'] = self.db_pass_var.get()
                cmd = [
                    'pg_dump',
                    f'-h{self.db_host_var.get()}',
                    f'-p{self.db_port_var.get()}',
                    f'-U{self.db_user_var.get()}',
                    '-F', 'p',  # Plain text format
                    db_name
                ]
            
            # Exécuter le dump
            result = subprocess.run(cmd, capture_output=True, text=True,
                                   env=env if sgbd == "PostgreSQL" else None)
            
            if result.returncode != 0:
                raise Exception(f"Erreur de dump: {result.stderr}")
            
            # Écrire le fichier
            with open(backup_path, 'w') as f:
                f.write(result.stdout)
            
            final_path = backup_path
            
            # Compression si demandée
            if self.compress_var.get():
                compressed_path = Path(str(backup_path) + '.gz')
                with open(backup_path, 'rb') as f_in:
                    with gzip.open(compressed_path, 'wb') as f_out:
                        shutil.copyfileobj(f_in, f_out)
                backup_path.unlink()  # Supprimer le fichier non compressé
                final_path = compressed_path
            
            # Rotation si activée
            if self.rotation_enabled_var.get():
                self.apply_rotation()
            
            # Automatisation si demandée
            if self.auto_backup_var.get():
                self.setup_cron()
            
            # Log
            self.log_backup(True, str(final_path))
            
            # Message de succès
            size_mb = final_path.stat().st_size / (1024 * 1024)
            self.root.after(0, lambda: messagebox.showinfo(
                "✓ Succès", 
                f"Sauvegarde réussie !\n\n"
                f"Fichier: {final_path.name}\n"
                f"Taille: {size_mb:.2f} Mo\n"
                f"Emplacement: {final_path.parent}"
            ))
            self.root.after(0, lambda: self.status_label.config(
                text="Sauvegarde réussie ✓", foreground="green"))
        
        except Exception as e:
            self.log_backup(False, str(e))
            self.root.after(0, lambda: messagebox.showerror(
                "✗ Erreur", 
                f"Échec de la sauvegarde:\n{str(e)}"
            ))
            self.root.after(0, lambda: self.status_label.config(
                text="Échec de la sauvegarde", foreground="red"))
        
        finally:
            self.root.after(0, self.progress.stop)
            self.root.after(0, lambda: self.backup_btn.configure(state='normal', bg='#4CAF50'))
    
    def apply_rotation(self):
        """Supprimer les anciennes sauvegardes selon la politique de rotation"""
        try:
            period = self.rotation_period_var.get()
            
            # Calculer le nombre de jours
            if period == "Personnalisé":
                days = int(self.custom_days_var.get())
            else:
                days_map = {
                    "1 semaine": 7,
                    "2 semaines": 14,
                    "3 semaines": 21,
                    "1 mois": 30,
                    "2 mois": 60,
                    "3 mois": 90
                }
                days = days_map.get(period, 30)
            
            cutoff_date = datetime.now() - timedelta(days=days)
            backup_dir = Path(self.backup_dir_var.get())
            db_name = self.db_name_var.get()
            
            # Chercher les anciennes sauvegardes
            for file in backup_dir.glob(f"backup_{db_name}_*.sql*"):
                if file.stat().st_mtime < cutoff_date.timestamp():
                    file.unlink()
                    print(f"Supprimé: {file.name}")
        
        except Exception as e:
            print(f"Erreur rotation: {e}")
    
    def setup_cron(self):
        """Configurer la tâche cron pour automatisation"""
        try:
            schedule = self.cron_schedule_var.get()
            
            # Mapping des planifications vers crontab
            cron_map = {
                "Quotidien (2h00)": "0 2 * * *",
                "Quotidien (3h00)": "0 3 * * *",
                "Tous les 2 jours (2h00)": "0 2 */2 * *",
                "Hebdomadaire (dimanche 2h00)": "0 2 * * 0",
                "Mensuel (1er du mois 2h00)": "0 2 1 * *"
            }
            
            cron_time = cron_map.get(schedule, "0 2 * * *")
            
            # Créer le script de sauvegarde
            script_path = self.app_dir / "auto_backup.sh"
            python_exec = sys.executable
            
            script_content = f"""#!/bin/bash
# Auto-backup script
cd {self.app_dir}
{python_exec} {__file__} --auto-run
"""
            
            with open(script_path, 'w') as f:
                f.write(script_content)
            
            script_path.chmod(0o755)
            
            # Ajouter à crontab
            cron_line = f"{cron_time} {script_path} >> {self.logs_dir}/cron.log 2>&1\n"
            
            # Récupérer le crontab existant
            result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
            existing_cron = result.stdout if result.returncode == 0 else ""
            
            # Vérifier si notre ligne existe déjà
            if str(script_path) not in existing_cron:
                new_cron = existing_cron + cron_line
                subprocess.run(['crontab', '-'], input=new_cron, text=True)
                messagebox.showinfo("✓ Automatisation", 
                                  f"Sauvegarde automatique configurée:\n{schedule}")
        
        except Exception as e:
            messagebox.showerror("Erreur", f"Échec configuration automatisation:\n{str(e)}")
    
    def log_backup(self, success, details):
        """Enregistrer un log de sauvegarde"""
        log_file = self.logs_dir / "backup.log"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "SUCCESS" if success else "FAILED"
        
        with open(log_file, 'a') as f:
            f.write(f"[{timestamp}] {status} - {self.db_name_var.get()} - {details}\n")
    
    def show_logs(self):
        """Afficher l'historique des sauvegardes"""
        log_window = tk.Toplevel(self.root)
        log_window.title("Historique des sauvegardes")
        log_window.geometry("700x400")
        
        text_area = scrolledtext.ScrolledText(log_window, wrap=tk.WORD, width=80, height=20)
        text_area.pack(fill='both', expand=True, padx=10, pady=10)
        
        log_file = self.logs_dir / "backup.log"
        if log_file.exists():
            with open(log_file, 'r') as f:
                text_area.insert('1.0', f.read())
        else:
            text_area.insert('1.0', "Aucun historique disponible")
        
        text_area.configure(state='disabled')
    
    def save_profile(self):
        """Enregistrer un profil de configuration"""
        profile_name = self.profile_name_var.get()
        if not profile_name:
            messagebox.showerror("Erreur", "Veuillez entrer un nom de profil")
            return
        
        config = {
            'sgbd': self.sgbd_var.get(),
            'db_name': self.db_name_var.get(),
            'db_user': self.db_user_var.get(),
            'db_host': self.db_host_var.get(),
            'db_port': self.db_port_var.get(),
            'backup_dir': self.backup_dir_var.get(),
            'rotation_enabled': self.rotation_enabled_var.get(),
            'rotation_period': self.rotation_period_var.get(),
            'custom_days': self.custom_days_var.get(),
            'compress': self.compress_var.get(),
            'auto_backup': self.auto_backup_var.get(),
            'cron_schedule': self.cron_schedule_var.get()
        }
        
        profile_path = self.profiles_dir / f"{profile_name}.json"
        with open(profile_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        messagebox.showinfo("✓ Succès", f"Profil '{profile_name}' enregistré")
    
    def load_profile(self):
        """Charger un profil de configuration"""
        profile_name = self.profile_name_var.get()
        if not profile_name:
            # Proposer une liste
            profiles = [f.stem for f in self.profiles_dir.glob("*.json")]
            if not profiles:
                messagebox.showinfo("Info", "Aucun profil enregistré")
                return
            
            # Dialog pour choisir un profil
            choice_window = tk.Toplevel(self.root)
            choice_window.title("Choisir un profil")
            choice_window.geometry("300x200")
            
            ttk.Label(choice_window, text="Profils disponibles:").pack(pady=10)
            
            listbox = tk.Listbox(choice_window, height=6)
            listbox.pack(fill='both', expand=True, padx=10, pady=10)
            
            for profile in profiles:
                listbox.insert(tk.END, profile)
            
            def on_select():
                if listbox.curselection():
                    selected = listbox.get(listbox.curselection())
                    self.profile_name_var.set(selected)
                    choice_window.destroy()
                    self.load_profile()
            
            ttk.Button(choice_window, text="Charger", command=on_select).pack(pady=10)
            return
        
        profile_path = self.profiles_dir / f"{profile_name}.json"
        if not profile_path.exists():
            messagebox.showerror("Erreur", f"Profil '{profile_name}' introuvable")
            return
        
        with open(profile_path, 'r') as f:
            config = json.load(f)
        
        # Charger les valeurs
        self.sgbd_var.set(config.get('sgbd', 'MySQL/MariaDB'))
        self.db_name_var.set(config.get('db_name', ''))
        self.db_user_var.set(config.get('db_user', ''))
        self.db_host_var.set(config.get('db_host', 'localhost'))
        self.db_port_var.set(config.get('db_port', '3306'))
        self.backup_dir_var.set(config.get('backup_dir', ''))
        self.rotation_enabled_var.set(config.get('rotation_enabled', False))
        self.rotation_period_var.set(config.get('rotation_period', '1 mois'))
        self.custom_days_var.set(config.get('custom_days', ''))
        self.compress_var.set(config.get('compress', True))
        self.auto_backup_var.set(config.get('auto_backup', False))
        self.cron_schedule_var.set(config.get('cron_schedule', 'Quotidien (2h00)'))
        
        # Mettre à jour l'UI
        self.toggle_rotation()
        self.toggle_automation()
        self.on_rotation_change()
        
        messagebox.showinfo("✓ Succès", f"Profil '{profile_name}' chargé")
    
    def load_last_config(self):
        """Charger la dernière configuration utilisée"""
        last_config = self.profiles_dir / "_last.json"
        if last_config.exists():
            self.profile_name_var.set("_last")
            self.load_profile()
    
    def save_last_config(self):
        """Enregistrer la dernière configuration"""
        self.profile_name_var.set("_last")
        self.save_profile()

def main():
    """Point d'entrée principal"""
    
    # Mode auto-run pour cron
    if len(sys.argv) > 1 and sys.argv[1] == '--auto-run':
        # Charger la dernière config et exécuter
        # TODO: Implémenter l'exécution automatique
        print("Mode auto-run")
        sys.exit(0)
    
    root = tk.Tk()
    app = DBBackupTool(root)
    
    # Enregistrer la config à la fermeture
    def on_closing():
        app.save_last_config()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
