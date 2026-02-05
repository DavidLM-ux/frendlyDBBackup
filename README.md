# DB Backup Tool - Outil de Sauvegarde de Bases de Données

![Version](https://img.shields.io/badge/version-1.0-blue)
![License](https://img.shields.io/badge/license-GPL%20v3-green)
![Python](https://img.shields.io/badge/python-3.6%2B-blue)

## Description

Outil graphique simple et intuitif pour la sauvegarde de bases de données, conçu pour les utilisateurs non-techniciens (garagistes, PME, artisans, etc.).

### Fonctionnalités principales

✅ **Interface graphique intuitive** - Aucune ligne de commande nécessaire
✅ **Multi-SGBD** - Support MySQL/MariaDB et PostgreSQL
✅ **Profils de configuration** - Enregistrer et charger des configurations
✅ **Compression automatique** - Économie d'espace disque (gzip)
✅ **Rotation des sauvegardes** - Suppression automatique des anciennes sauvegardes
✅ **Automatisation** - Planification via cron
✅ **Historique** - Journal des sauvegardes réussies/échouées
✅ **Test de connexion** - Vérifier les paramètres avant la sauvegarde
✅ **Icône de bureau** - Lancement en double-clic

## 🚀 Installation

### Prérequis

- **Système** : Ubuntu 20.04+ (ou toute distribution Debian-based)
- **Python** : 3.6+
- **Dépendances système** :
  - `python3-tk` (interface graphique)
  - `mysql-client` (pour MySQL/MariaDB)
  - `postgresql-client` (pour PostgreSQL)

### Installation automatique

```bash
# Extraire l'archive
unzip db-backup-tool.zip
cd db-backup-tool

# Lancer l'installation
./install.sh
```

Le script d'installation :
- Vérifie les dépendances
- Copie les fichiers dans `~/.local/share/db-backup-tool`
- Crée l'icône de bureau
- Ajoute l'entrée dans le menu Applications

### Installation manuelle des dépendances

```bash
# Python et tkinter
sudo apt update
sudo apt install python3 python3-tk

# Client MySQL (optionnel)
sudo apt install mysql-client

# Client PostgreSQL (optionnel)
sudo apt install postgresql-client
```

## Utilisation

### Lancement de l'application

**Via l'interface graphique** :
- Double-clic sur l'icône du bureau
- Menu Applications → Utilitaires → Sauvegarde BDD

**Via la ligne de commande** :
```bash
python3 ~/.local/share/db-backup-tool/db_backup.py
```

### Utilisation basique

1. Remplir les paramètres de connexion
2. Tester la connexion
3. Choisir le dossier de destination
4. Cliquer sur "Sauvegarder maintenant"

### Configuration avancée

#### Profils
Les profils permettent de sauvegarder des configurations (sans les mots de passe) :

```json
{
  "sgbd": "MySQL/MariaDB",
  "db_name": "ma_base",
  "db_user": "utilisateur",
  "db_host": "localhost",
  "db_port": "3306",
  "backup_dir": "/home/user/sauvegardes",
  "rotation_enabled": true,
  "rotation_period": "1 mois",
  "compress": true,
  "auto_backup": true,
  "cron_schedule": "Quotidien (2h00)"
}
```

Emplacement : `~/.local/share/db-backup-tool/profiles/`

#### Rotation des sauvegardes

Politique de rotation disponible :
- 1 semaine (7 jours)
- 2 semaines (14 jours)
- 3 semaines (21 jours)
- 1 mois (30 jours)
- 2 mois (60 jours)
- 3 mois (90 jours)
- Personnalisé (nombre de jours au choix)

La rotation s'applique à chaque nouvelle sauvegarde.

#### Automatisation

Planifications disponibles :
- Quotidien à 2h00 : `0 2 * * *`
- Quotidien à 3h00 : `0 3 * * *`
- Tous les 2 jours : `0 2 */2 * *`
- Hebdomadaire (dimanche) : `0 2 * * 0`
- Mensuel (1er du mois) : `0 2 1 * *`

Les tâches cron sont ajoutées automatiquement via `crontab`.

## Structure du projet

```
db-backup-tool/
├── db_backup.py              # Application principale
├── install.sh                # Script d'installation
├── GUIDE_UTILISATEUR.md      # Documentation utilisateur
├── README.md                 # Ce fichier
├── LICENSE                   # Licence GPL v3
├── icons/
│   └── icon.svg              # Icône de l'application
├── profiles/                 # Profils de configuration
│   ├── _last.json            # Dernière configuration utilisée
│   └── *.json                # Profils utilisateur
└── logs/
    ├── backup.log            # Historique des sauvegardes
    └── cron.log              # Logs des sauvegardes automatiques
```

## Architecture technique

### Dépendances Python

- **tkinter** : Interface graphique
- **subprocess** : Exécution des commandes mysqldump/pg_dump
- **gzip** : Compression des sauvegardes
- **json** : Gestion des profils
- **threading** : Exécution asynchrone des sauvegardes
- **datetime** : Gestion des dates et rotation

### Commandes utilisées

**MySQL/MariaDB** :
```bash
mysqldump -h<host> -P<port> -u<user> -p<password> \
  --single-transaction --routines --triggers <database>
```

**PostgreSQL** :
```bash
pg_dump -h<host> -p<port> -U<user> -F p <database>
```

### Format des sauvegardes

```
backup_<database>_<YYYYMMDD>_<HHMMSS>.sql[.gz]
```

Exemple :
```
backup_dolibarr_20260130_143025.sql.gz
```

### Logs

**Format des logs** :
```
[2026-01-30 14:30:25] SUCCESS - dolibarr - /home/user/backups/backup_dolibarr_20260130_143025.sql.gz
[2026-01-30 15:45:10] FAILED - dolibarr - Error: Access denied for user
```

## 🛠️ Développement

### Prérequis développeur

```bash
# Clone ou extraction du projet
cd db-backup-tool

# Rendre exécutable
chmod +x db_backup.py install.sh

# Tester l'application
python3 db_backup.py
```

### Structure du code

```python
class DBBackupTool:
    def __init__(self, root)           # Initialisation UI
    def setup_ui(self)                 # Construction interface
    def test_connection(self)          # Test connexion BDD
    def perform_backup(self)           # Exécution sauvegarde
    def apply_rotation(self)           # Rotation des fichiers
    def setup_cron(self)               # Configuration automatisation
    def save_profile(self)             # Sauvegarde profil
    def load_profile(self)             # Chargement profil
    def log_backup(self, ...)          # Enregistrement logs
```

### Personnalisation

**Ajouter un nouveau SGBD** :

1. Ajouter dans la liste des SGBD :
```python
sgbd_combo = ttk.Combobox(conn_frame, values=["MySQL/MariaDB", "PostgreSQL", "MongoDB"])
```

2. Ajouter la logique de dump dans `perform_backup()` :
```python
elif sgbd == "MongoDB":
    cmd = ['mongodump', '--host', host, '--port', port, ...]
```

**Ajouter une nouvelle planification** :

```python
cron_map = {
    "Quotidien (2h00)": "0 2 * * *",
    "Ma nouvelle planification": "0 4 * * 1,3,5"  # Lundi, mercredi, vendredi à 4h
}
```

## Dépannage

### Problèmes courants

**Erreur "module tkinter not found"** :
```bash
sudo apt install python3-tk
```

**Erreur "mysqldump: command not found"** :
```bash
sudo apt install mysql-client
```

**Erreur "pg_dump: command not found"** :
```bash
sudo apt install postgresql-client
```

**L'icône de bureau ne fonctionne pas** :
```bash
# Vérifier les permissions
chmod +x ~/Bureau/db-backup-tool.desktop

# Autoriser l'exécution
gio set ~/Bureau/db-backup-tool.desktop metadata::trusted true
```

**Les sauvegardes automatiques ne fonctionnent pas** :
```bash
# Vérifier le crontab
crontab -l

# Vérifier les logs
cat ~/.local/share/db-backup-tool/logs/cron.log
```

## TODO / Améliorations futures

- [ ] Support MongoDB
- [ ] Support SQLite
- [ ] Chiffrement des sauvegardes
- [ ] Upload automatique vers cloud (S3, FTP, etc.)
- [ ] Notifications par email
- [ ] Interface web optionnelle
- [ ] Restauration depuis l'interface
- [ ] Comparaison de sauvegardes
- [ ] Export/import de profils
- [ ] Mode sombre de l'interface

## Contribution

Les contributions sont les bienvenues !

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amelioration`)
3. Commit les changements (`git commit -m 'Ajout fonctionnalité'`)
4. Push vers la branche (`git push origin feature/amelioration`)
5. Ouvrir une Pull Request

## Licence

Ce projet est sous licence GPL v3. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## Auteur

**David LE MEUR** - lemeur.david@proton.me  
Consultant Linux / Pentester

## Remerciements

- Communauté Ubuntu pour l'inspiration
- Utilisateurs non-techniciens pour leurs retours
- Philosophie GNU/FSF

---

**Version** : 1.0
**Date** : Janvier 2026

Pour toute question ou suggestion : [Créer une issue](https://github.com/votre-repo/issues)
