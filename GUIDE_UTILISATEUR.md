# Guide Utilisateur - Sauvegarde de Base de Données

## 📋 Table des matières
1. [Installation](#installation)
2. [Première utilisation](#première-utilisation)
3. [Sauvegarde manuelle](#sauvegarde-manuelle)
4. [Sauvegarde automatique](#sauvegarde-automatique)
5. [Profils](#profils)
6. [Rotation des sauvegardes](#rotation-des-sauvegardes)
7. [Dépannage](#dépannage)

---

## 🚀 Installation

### Étape 1 : Télécharger le programme
Décompressez l'archive `db-backup-tool.zip` dans un dossier de votre choix.

### Étape 2 : Lancer l'installation
1. Ouvrez le dossier décompressé
2. Double-cliquez sur `install.sh`
3. Si demandé, choisissez "Exécuter dans un terminal"
4. Entrez votre mot de passe si nécessaire

### Étape 3 : L'icône est créée
Une fois l'installation terminée, vous trouverez l'icône :
- Sur votre bureau : **Sauvegarde BDD**
- Dans le menu Applications → Utilitaires

---

## 🎯 Première utilisation

### 1. Lancer l'application
Double-cliquez sur l'icône **Sauvegarde BDD**

### 2. Remplir les informations de connexion

#### Type de base
Choisissez le type de votre base de données :
- **MySQL/MariaDB** : Pour Dolibarr, WordPress, etc.
- **PostgreSQL** : Pour d'autres applications

#### Informations de connexion
- **Nom de la base** : Le nom exact de votre base (ex: `dolibarr`)
- **Hôte** : Généralement `localhost` (ordinateur local)
- **Port** : 
  - MySQL/MariaDB : `3306` (par défaut)
  - PostgreSQL : `5432` (par défaut)
- **Utilisateur** : Votre nom d'utilisateur de base de données
- **Mot de passe** : Le mot de passe de l'utilisateur

> 💡 **Astuce** : Ces informations se trouvent généralement dans le fichier de configuration de votre application (ex: `conf.php` pour Dolibarr)

### 3. Tester la connexion
Cliquez sur **🔍 Tester la connexion** pour vérifier que tout fonctionne.

### 4. Choisir la destination
Cliquez sur **Parcourir...** et choisissez où sauvegarder vos fichiers.

> 💡 **Conseil** : Choisissez un dossier que vous sauvegardez régulièrement (Dropbox, OneDrive, disque externe, etc.)

---

## 💾 Sauvegarde manuelle

### Faire une sauvegarde maintenant

1. Remplissez les informations de connexion
2. Choisissez le dossier de destination
3. (Optionnel) Cochez **Compresser la sauvegarde** (recommandé)
4. Cliquez sur **▶️ Sauvegarder maintenant**

La sauvegarde démarre immédiatement. Un message vous confirmera le succès.

### Format des fichiers
Les fichiers créés suivent ce format :
```
backup_nom_base_20260130_143025.sql.gz
```
- `nom_base` : Nom de votre base
- `20260130` : Date (AAAAMMJJ)
- `143025` : Heure (HHMMSS)
- `.sql.gz` : Fichier SQL compressé (si option cochée)

---

## ⏰ Sauvegarde automatique

### Configurer la sauvegarde automatique

1. Cochez **Programmer des sauvegardes automatiques**
2. Choisissez la fréquence :
   - **Quotidien (2h00)** : Tous les jours à 2h du matin
   - **Quotidien (3h00)** : Tous les jours à 3h du matin
   - **Tous les 2 jours** : Un jour sur deux
   - **Hebdomadaire** : Tous les dimanches
   - **Mensuel** : Le 1er de chaque mois

3. Remplissez tous les autres paramètres
4. Cliquez sur **▶️ Sauvegarder maintenant**

La première sauvegarde s'exécute immédiatement, et les suivantes selon votre planning.

> ⚠️ **Important** : L'ordinateur doit être allumé à l'heure prévue pour que la sauvegarde s'exécute.

---

## 👤 Profils

Les profils vous permettent de sauvegarder vos configurations.

### Créer un profil

1. Remplissez toutes les informations
2. En haut, dans **Nom du profil**, tapez un nom (ex: "Dolibarr garage")
3. Cliquez sur **Enregistrer**

### Charger un profil

1. Dans **Nom du profil**, tapez le nom du profil
2. Cliquez sur **Charger**

OU

1. Laissez le champ vide
2. Cliquez sur **Charger**
3. Choisissez dans la liste

> 💡 **Astuce** : Le mot de passe n'est jamais sauvegardé pour des raisons de sécurité.

---

## 🔄 Rotation des sauvegardes

La rotation supprime automatiquement les anciennes sauvegardes.

### Activer la rotation

1. Cochez **Activer la rotation automatique**
2. Choisissez la durée de conservation :
   - **1 semaine** : Garde 7 jours
   - **2 semaines** : Garde 14 jours
   - **3 semaines** : Garde 21 jours
   - **1 mois** : Garde 30 jours
   - **2 mois** : Garde 60 jours
   - **3 mois** : Garde 90 jours
   - **Personnalisé** : Vous choisissez le nombre de jours

### Comment ça fonctionne ?

À chaque nouvelle sauvegarde, les fichiers plus anciens que la période choisie sont automatiquement supprimés.

**Exemple** :
- Période : 1 mois (30 jours)
- Date du jour : 30 janvier 2026
- Fichiers supprimés : Tous ceux d'avant le 31 décembre 2025

---

## 📊 Historique

### Voir l'historique des sauvegardes

Cliquez sur **📋 Voir l'historique** pour afficher :
- La date et l'heure de chaque sauvegarde
- Le nom de la base sauvegardée
- Le statut (réussi ou échoué)
- Le chemin du fichier créé

---

## 🛠️ Dépannage

### Erreur "Client non installé"

**Problème** : Le programme de sauvegarde n'est pas installé.

**Solution pour MySQL/MariaDB** :
```bash
sudo apt install mysql-client
```

**Solution pour PostgreSQL** :
```bash
sudo apt install postgresql-client
```

### Erreur "Échec de la connexion"

**Vérifications** :
1. Le nom de la base est-il correct ?
2. L'utilisateur et le mot de passe sont-ils corrects ?
3. Le serveur est-il démarré ?

**Pour vérifier le serveur MySQL** :
```bash
sudo systemctl status mysql
```

**Pour démarrer le serveur** :
```bash
sudo systemctl start mysql
```

### Erreur "Permission refusée"

Le dossier de destination n'est peut-être pas accessible en écriture.

**Solution** : Choisissez un dossier dans votre répertoire personnel (Documents, Téléchargements, etc.)

### La sauvegarde automatique ne fonctionne pas

**Vérifications** :
1. L'ordinateur était-il allumé à l'heure prévue ?
2. Vérifiez le fichier log : `~/.local/share/db-backup-tool/logs/cron.log`

**Voir les tâches programmées** :
```bash
crontab -l
```

### L'icône ne s'affiche pas

**Solution 1** : Rafraîchir le bureau
```bash
killall nautilus
```

**Solution 2** : Autoriser manuellement
1. Clic droit sur l'icône
2. Propriétés → Permissions
3. Cocher "Autoriser l'exécution du fichier comme un programme"

---

## 📞 Support

### Où trouver de l'aide ?

- Fichier log principal : `~/.local/share/db-backup-tool/logs/backup.log`
- Fichier log cron : `~/.local/share/db-backup-tool/logs/cron.log`

### Informations système utiles

Pour obtenir de l'aide, notez :
- Version d'Ubuntu : `lsb_release -a`
- Version Python : `python3 --version`
- Version MySQL : `mysql --version`

---

## ✅ Bonnes pratiques

1. **Testez régulièrement vos sauvegardes**
   - Vérifiez qu'elles se créent bien
   - Testez la restauration sur une base de test

2. **Multipliez les sauvegardes**
   - Sauvegarde locale sur l'ordinateur
   - Copie sur un disque externe
   - Copie dans le cloud (Dropbox, Google Drive, etc.)

3. **Surveillez l'espace disque**
   - Les sauvegardes prennent de la place
   - Utilisez la rotation pour limiter la quantité

4. **Sécurisez vos sauvegardes**
   - Protégez l'accès au dossier de sauvegarde
   - Ne partagez jamais vos fichiers de sauvegarde

---

## 📝 Notes importantes

- ⚠️ Les mots de passe ne sont jamais sauvegardés dans les profils
- ⚠️ Pour les sauvegardes automatiques, l'ordinateur doit être allumé
- ⚠️ Testez toujours une sauvegarde avant de compter dessus
- ✅ La compression économise beaucoup d'espace disque
- ✅ La rotation évite de remplir votre disque dur

---

**Version** : 1.0
**Date** : Janvier 2026
**Licence** : GPL v3
