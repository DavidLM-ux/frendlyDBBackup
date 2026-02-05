# 🚀 Démarrage Rapide - Sauvegarde Base de Données

## Installation en 3 étapes

### 1️⃣ Extraire l'archive
```
Double-cliquez sur db-backup-tool.zip
→ Extraire tout
```

### 2️⃣ Installer
```
Double-cliquez sur install.sh
→ Choisir "Exécuter dans un terminal"
→ Entrer votre mot de passe si demandé
```

### 3️⃣ Lancer
```
Double-cliquez sur l'icône "Sauvegarde BDD" sur le bureau
```

---

## ⚡ Première sauvegarde en 5 minutes

### Étape 1 : Connexion
```
Type de base: MySQL/MariaDB
Nom de la base: dolibarr          ← Votre base
Hôte: localhost
Port: 3306
Utilisateur: root                  ← Votre utilisateur
Mot de passe: ********             ← Votre mot de passe
```

### Étape 2 : Tester
```
Cliquez sur "🔍 Tester la connexion"
→ Message "✓ Connexion réussie"
```

### Étape 3 : Destination
```
Cliquez sur "Parcourir..."
→ Choisir: Documents/Sauvegardes
```

### Étape 4 : Options
```
✓ Compresser la sauvegarde         ← Recommandé
✓ Rotation: 1 mois                 ← Garde 30 jours
```

### Étape 5 : Sauvegarder
```
Cliquez sur "▶️ Sauvegarder maintenant"
→ Patientez quelques secondes
→ Message "✓ Sauvegarde réussie!"
```

---

## 🔄 Automatiser (optionnel)

```
✓ Programmer des sauvegardes automatiques
Fréquence: Quotidien (2h00)

Cliquez sur "▶️ Sauvegarder maintenant"
→ La première sauvegarde s'exécute
→ Les suivantes à 2h du matin chaque jour
```

---

## 💾 Profil pour réutiliser

### Sauvegarder la configuration
```
Nom du profil: Mon_Garage           ← Votre nom
Cliquez sur "Enregistrer"
→ Configuration sauvegardée
```

### Réutiliser plus tard
```
Nom du profil: Mon_Garage
Cliquez sur "Charger"
→ Tous les champs sont remplis
→ Il ne reste qu'à entrer le mot de passe
```

---

## ❓ Où trouver mes informations ?

### Pour Dolibarr
```
Fichier: htdocs/conf/conf.php

Chercher:
$dolibarr_main_db_name = 'dolibarr';     ← Nom de la base
$dolibarr_main_db_user = 'dolibarr';     ← Utilisateur
$dolibarr_main_db_pass = 'motdepasse';   ← Mot de passe
```

### Pour WordPress
```
Fichier: wp-config.php

Chercher:
define('DB_NAME', 'wordpress');           ← Nom de la base
define('DB_USER', 'wp_user');             ← Utilisateur
define('DB_PASSWORD', 'motdepasse');      ← Mot de passe
```

---

## 📁 Où sont mes sauvegardes ?

### Format du nom
```
backup_dolibarr_20260130_143025.sql.gz
       └─┬──┘  └───┬───┘ └──┬──┘
      Base    Date     Heure
```

### Emplacement
```
Le dossier que vous avez choisi à l'étape 3

Exemple:
/home/votre_nom/Documents/Sauvegardes/
  backup_dolibarr_20260130_143025.sql.gz
  backup_dolibarr_20260131_020000.sql.gz
  backup_dolibarr_20260201_020000.sql.gz
  ...
```

---

## 🛠️ Problèmes courants

### "Client non installé"
```bash
# Pour MySQL/MariaDB
sudo apt install mysql-client

# Pour PostgreSQL
sudo apt install postgresql-client
```

### "Échec de la connexion"
```
→ Vérifier le nom de la base
→ Vérifier l'utilisateur et le mot de passe
→ S'assurer que le serveur est démarré
```

### L'icône ne fonctionne pas
```
Clic droit sur l'icône
→ Propriétés
→ Permissions
→ ✓ Autoriser l'exécution
```

---

## 📞 Aide rapide

### Historique des sauvegardes
```
Dans l'application:
Cliquez sur "📋 Voir l'historique"
```

### Fichiers de log
```
~/.local/share/db-backup-tool/logs/backup.log
```

### Documentation complète
```
Ouvrir: GUIDE_UTILISATEUR.md
```

---

## ✅ Checklist succès

- [ ] Application installée et icône visible
- [ ] Connexion testée avec succès
- [ ] Première sauvegarde manuelle réussie
- [ ] Fichier de sauvegarde vérifié
- [ ] Profil enregistré (optionnel)
- [ ] Automatisation configurée (optionnel)

---

## 🎯 Prochaines étapes

1. **Testez régulièrement** vos sauvegardes
2. **Copiez** sur un disque externe mensuel
3. **Vérifiez** l'historique périodiquement
4. **Surveillez** l'espace disque disponible

---

**Besoin d'aide ?**
- Guide complet : `GUIDE_UTILISATEUR.md`
- Exemples : `EXEMPLES.md`
- Technique : `README.md`

**Version** : 1.0 | **License** : GPL v3
