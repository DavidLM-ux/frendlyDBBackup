# Exemples d'utilisation - DB Backup Tool

Ce document présente des exemples concrets d'utilisation de l'outil selon différents profils d'utilisateurs.

---

## 🚗 Cas 1 : Garage automobile avec Dolibarr

**Contexte** : 
- Application : Dolibarr ERP
- Base de données : MySQL
- Besoin : Sauvegarde quotidienne, conservation 1 mois

### Configuration

```
Type de base: MySQL/MariaDB
Nom de la base: dolibarr
Hôte: localhost
Port: 3306
Utilisateur: dolibarr
Mot de passe: [votre mot de passe]

Dossier de sauvegarde: /home/garage/Documents/Sauvegardes_Dolibarr
✓ Compresser la sauvegarde
✓ Rotation: 1 mois
✓ Automatisation: Quotidien (2h00)
```

### Résultat

- Sauvegarde automatique tous les jours à 2h du matin
- Fichiers gardés pendant 30 jours
- Fichiers compressés pour économiser l'espace
- Nom des fichiers : `backup_dolibarr_20260130_020000.sql.gz`

**Espace disque estimé** :
- Base 500 Mo → Sauvegarde ~50 Mo (compression)
- 30 sauvegardes × 50 Mo = ~1.5 Go total

---

## 🏪 Cas 2 : Petit commerce avec WooCommerce

**Contexte** :
- Application : WordPress + WooCommerce
- Base de données : MySQL
- Besoin : Sauvegarde hebdomadaire avant mise à jour

### Configuration

```
Type de base: MySQL/MariaDB
Nom de la base: wordpress_shop
Hôte: localhost
Port: 3306
Utilisateur: wp_user
Mot de passe: [votre mot de passe]

Dossier de sauvegarde: /home/shop/Dropbox/Backups_WP
✓ Compresser la sauvegarde
✓ Rotation: 3 mois
Automatisation: Hebdomadaire (dimanche 2h00)
```

### Résultat

- Sauvegarde automatique tous les dimanches
- Conservation pendant 3 mois (12 sauvegardes)
- Synchronisation automatique vers Dropbox
- Possibilité de faire une sauvegarde manuelle avant chaque mise à jour

---

## 🏥 Cas 3 : Cabinet médical avec plusieurs bases

**Contexte** :
- Plusieurs bases de données pour différents logiciels
- Besoin : Profils séparés pour chaque application

### Profil 1 : Logiciel de gestion patients

```
Nom du profil: Patients_Medical
Type de base: PostgreSQL
Nom de la base: medical_patients
Utilisateur: med_user
Dossier: /backup/medical/patients
Rotation: 2 mois
Automatisation: Quotidien (3h00)
```

### Profil 2 : Logiciel de comptabilité

```
Nom du profil: Compta_Cabinet
Type de base: MySQL/MariaDB
Nom de la base: cabinet_compta
Utilisateur: compta_user
Dossier: /backup/medical/compta
Rotation: 3 mois
Automatisation: Hebdomadaire (dimanche 2h00)
```

### Utilisation

1. Créer et enregistrer chaque profil
2. Charger le profil voulu pour chaque sauvegarde
3. Les sauvegardes automatiques fonctionnent indépendamment

---

## 🏢 Cas 4 : PME avec serveur distant

**Contexte** :
- Base de données sur un serveur distant
- Besoin : Sauvegarde locale du serveur distant

### Configuration

```
Type de base: MySQL/MariaDB
Nom de la base: entreprise_erp
Hôte: db.monentreprise.local
Port: 3306
Utilisateur: backup_user
Mot de passe: [mot de passe]

Dossier de sauvegarde: /mnt/nas/backups/db
✓ Compresser la sauvegarde
✓ Rotation: 2 semaines
Automatisation: Tous les 2 jours (2h00)
```

### Points d'attention

- S'assurer que le serveur distant est accessible
- Vérifier les règles de pare-feu
- Utiliser un utilisateur avec droits de lecture seule si possible
- Monter le NAS au démarrage pour les sauvegardes automatiques

---

## 🎓 Cas 5 : Association avec ressources limitées

**Contexte** :
- Petit serveur, peu d'espace disque
- Besoin : Sauvegardes économes en espace

### Configuration

```
Type de base: MySQL/MariaDB
Nom de la base: asso_membres
Hôte: localhost
Port: 3306
Utilisateur: asso_user

Dossier de sauvegarde: /home/asso/backups
✓ Compresser la sauvegarde
✓ Rotation: 1 semaine (7 jours seulement !)
Automatisation: Quotidien (2h00)
```

### Stratégie d'économie

1. Rotation courte (7 jours) pour limiter l'espace
2. Compression activée (économie ~90%)
3. Copie manuelle mensuelle sur disque externe
4. Sauvegarde importante avant chaque intervention

---

## 📊 Cas 6 : Plusieurs clients à gérer

**Contexte** :
- Informaticien gérant plusieurs clients
- Besoin : Profils séparés par client

### Organisation

```
Profils créés:
- Client_Garage_Dupont
- Client_Boulangerie_Martin
- Client_Coiffeur_Bernard
- Client_Restaurant_Dubois
```

### Workflow

1. Créer un profil pour chaque client
2. Visiter le client → Charger son profil
3. Lancer la sauvegarde manuelle
4. Copier sur clé USB pour emporter
5. Profil suivant

**Gain de temps** : Plus besoin de noter/retaper les paramètres !

---

## 🔄 Cas 7 : Sauvegarde avant migration

**Contexte** :
- Migration vers un nouveau serveur
- Besoin : Sauvegarde complète ponctuelle

### Configuration

```
Type de base: MySQL/MariaDB
Nom de la base: production_db
Hôte: ancien-serveur.local
Port: 3306

Dossier de sauvegarde: /home/admin/migration/backup
✓ Compresser la sauvegarde
Rotation: NON activée (on garde tout)
Automatisation: NON (sauvegarde unique)
```

### Processus

1. Configurer les paramètres
2. **Tester la connexion** (important !)
3. Sauvegarder maintenant
4. Vérifier la taille et l'intégrité
5. Copier sur plusieurs supports
6. Procéder à la migration
7. Garder cette sauvegarde comme référence

---

## 💡 Bonnes pratiques par secteur

### Garage / Mécanique
- **Fréquence** : Quotidien
- **Rétention** : 1 mois
- **Backup externe** : Hebdomadaire sur disque externe
- **Note** : Avant chaque mise à jour Dolibarr

### Commerce / Vente
- **Fréquence** : Quotidien (après fermeture)
- **Rétention** : 2-3 mois
- **Backup cloud** : Synchroniser avec Dropbox/Drive
- **Note** : Sauvegardes manuelles avant soldes/inventaires

### Services / Consulting
- **Fréquence** : Hebdomadaire suffit souvent
- **Rétention** : 3 mois
- **Backup externe** : Mensuel
- **Note** : Avant chaque facturation importante

### Santé / Médical
- **Fréquence** : Quotidien (données sensibles)
- **Rétention** : 3 mois minimum
- **Backup externe** : Quotidien (RGPD)
- **Note** : Chiffrement recommandé

### Associations
- **Fréquence** : Hebdomadaire
- **Rétention** : 1 mois (budget limité)
- **Backup externe** : Mensuel
- **Note** : Avant assemblées générales

---

## 📈 Estimation des besoins en espace

| Taille base | Compression | Sauvegarde | 30 jours | 90 jours |
|-------------|-------------|------------|----------|----------|
| 100 Mo      | ~90%        | ~10 Mo     | 300 Mo   | 900 Mo   |
| 500 Mo      | ~90%        | ~50 Mo     | 1.5 Go   | 4.5 Go   |
| 1 Go        | ~85%        | ~150 Mo    | 4.5 Go   | 13.5 Go  |
| 5 Go        | ~80%        | ~1 Go      | 30 Go    | 90 Go    |
| 10 Go       | ~75%        | ~2.5 Go    | 75 Go    | 225 Go   |

**Note** : Les taux de compression dépendent du contenu (texte vs binaire).

---

## 🎯 Checklist avant déploiement

### Installation initiale
- [ ] Python3 et tkinter installés
- [ ] Client MySQL ou PostgreSQL installé
- [ ] Script install.sh exécuté
- [ ] Icône de bureau créée et fonctionnelle

### Premier backup
- [ ] Paramètres de connexion testés
- [ ] Dossier de destination accessible
- [ ] Première sauvegarde manuelle réussie
- [ ] Fichier de sauvegarde vérifié (taille cohérente)

### Configuration automatique
- [ ] Rotation configurée selon les besoins
- [ ] Automatisation configurée si nécessaire
- [ ] Cron vérifié avec `crontab -l`
- [ ] Test d'une sauvegarde automatique

### Sécurité
- [ ] Dossier de sauvegarde protégé
- [ ] Mot de passe non sauvegardé dans profil
- [ ] Copie externe planifiée
- [ ] Procédure de restauration testée

---

**Astuce finale** : Enregistrez ce document dans vos favoris et consultez les exemples correspondant à votre cas d'usage !
