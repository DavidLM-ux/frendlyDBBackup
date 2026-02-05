#!/bin/bash
#
# Script d'installation de DB Backup Tool
# Crée l'icône de bureau et configure les permissions
#

set -e

echo "==================================="
echo "Installation de DB Backup Tool"
echo "==================================="
echo ""

# Couleurs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Vérifier les dépendances
echo "Vérification des dépendances..."

# Python3
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python3 n'est pas installé${NC}"
    echo "Installation: sudo apt install python3"
    exit 1
fi
echo -e "${GREEN}✓ Python3 trouvé${NC}"

# tkinter
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo -e "${YELLOW}⚠ python3-tk n'est pas installé${NC}"
    echo "Installation automatique..."
    sudo apt install -y python3-tk
fi
echo -e "${GREEN}✓ Python3-tk disponible${NC}"

# MySQL client (optionnel)
if ! command -v mysql &> /dev/null; then
    echo -e "${YELLOW}⚠ Client MySQL non trouvé${NC}"
    echo "Pour sauvegarder MySQL/MariaDB, installez: sudo apt install mysql-client"
else
    echo -e "${GREEN}✓ Client MySQL trouvé${NC}"
fi

# PostgreSQL client (optionnel)
if ! command -v psql &> /dev/null; then
    echo -e "${YELLOW}⚠ Client PostgreSQL non trouvé${NC}"
    echo "Pour sauvegarder PostgreSQL, installez: sudo apt install postgresql-client"
else
    echo -e "${GREEN}✓ Client PostgreSQL trouvé${NC}"
fi

echo ""
echo "Configuration de l'application..."

# Répertoire d'installation
INSTALL_DIR="$HOME/.local/share/db-backup-tool"
mkdir -p "$INSTALL_DIR"

# Copier les fichiers
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cp "$SCRIPT_DIR/db_backup.py" "$INSTALL_DIR/"
chmod +x "$INSTALL_DIR/db_backup.py"

# Créer les répertoires nécessaires
mkdir -p "$INSTALL_DIR/profiles"
mkdir -p "$INSTALL_DIR/logs"
mkdir -p "$INSTALL_DIR/icons"

# Créer l'icône (version texte simple pour Ubuntu)
cat > "$INSTALL_DIR/icons/icon.svg" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<svg width="64" height="64" version="1.1" xmlns="http://www.w3.org/2000/svg">
 <rect x="8" y="12" width="48" height="40" rx="4" fill="#4CAF50"/>
 <rect x="12" y="16" width="40" height="32" rx="2" fill="#fff" opacity="0.3"/>
 <path d="m20 24h24m-24 8h24m-24 8h16" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
 <circle cx="48" cy="48" r="12" fill="#2196F3"/>
 <path d="m44 48h8m-4-4v8" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
</svg>
EOF

# Créer le lanceur de bureau
DESKTOP_FILE="$HOME/Bureau/db-backup-tool.desktop"
cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Sauvegarde BDD
Name[fr]=Sauvegarde de Base de Données
Comment=Outil simple de sauvegarde de bases de données
Comment[fr]=Outil simple de sauvegarde de bases de données
Exec=python3 $INSTALL_DIR/db_backup.py
Icon=$INSTALL_DIR/icons/icon.svg
Terminal=false
Categories=Utility;System;
StartupNotify=true
EOF

chmod +x "$DESKTOP_FILE"

# Si le dossier Bureau n'existe pas (Desktop en anglais)
if [ ! -d "$HOME/Bureau" ] && [ -d "$HOME/Desktop" ]; then
    cp "$DESKTOP_FILE" "$HOME/Desktop/"
    chmod +x "$HOME/Desktop/db-backup-tool.desktop"
fi

# Créer aussi dans le menu applications
APPS_DIR="$HOME/.local/share/applications"
mkdir -p "$APPS_DIR"
cp "$DESKTOP_FILE" "$APPS_DIR/"

# Mettre à jour le cache des icônes
if command -v update-desktop-database &> /dev/null; then
    update-desktop-database "$APPS_DIR" 2>/dev/null || true
fi

echo ""
echo -e "${GREEN}==================================="
echo "✓ Installation réussie !"
echo "===================================${NC}"
echo ""
echo "L'application a été installée dans:"
echo "  → $INSTALL_DIR"
echo ""
echo "Vous pouvez la lancer via:"
echo "  → Double-clic sur l'icône du bureau"
echo "  → Menu Applications → Utilitaires"
echo "  → Commande: python3 $INSTALL_DIR/db_backup.py"
echo ""
echo -e "${YELLOW}Note importante:${NC}"
echo "  Selon votre configuration, vous devrez peut-être:"
echo "  - Clic droit sur l'icône → Propriétés → Permissions → Autoriser l'exécution"
echo "  - Ou: clic droit → 'Autoriser le lancement'"
echo ""
echo "Profitez bien de l'application !"
