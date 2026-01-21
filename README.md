# Local IP Tray - Afficheur d'adresses IP locales

Application multi-plateforme (Windows/Linux) qui affiche une icône dans la zone de notification (system tray) et montre toutes vos adresses IP locales lorsque vous passez le curseur dessus.

## Fonctionnalités

- 🖼️ Icône dans la zone de notification (Windows/Linux)
- 📡 Affiche toutes les adresses IP locales au survol
- 🔄 Mise à jour automatique toutes les 5 secondes
- 🖱️ Menu contextuel avec option d'actualisation manuelle
- 🎨 Icône simple et claire avec les lettres "IP"
- 🐧 Compatible Windows et Linux

## Installation

### Prérequis Linux

Sur Linux, installez d'abord les dépendances système pour le system tray :

```bash
# Ubuntu/Debian
sudo apt-get install python3-gi gir1.2-appindicator3-0.1 libcairo2-dev

# Fedora
sudo dnf install python3-gobject gtk3 libappindicator-gtk3 cairo-devel gnome-shell-extension-appindicator

# Arch Linux
sudo pacman -S python-gobject gtk3 libappindicator-gtk3 cairo
```

**Important pour GNOME (Fedora/Ubuntu avec GNOME) :**

GNOME nécessite l'extension "AppIndicator and KStatusNotifierItem Support" pour afficher les icônes de system tray.

1. Installez l'extension via le gestionnaire d'extensions GNOME :
   ```bash
   # Fedora
   sudo dnf install gnome-shell-extension-appindicator
   gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com
   ```

2. Ou installez-la manuellement depuis : https://extensions.gnome.org/extension/615/appindicator-support/

3. Redémarrez GNOME Shell : `Alt+F2`, tapez `r`, puis Entrée (ou déconnectez-vous/reconnectez-vous)

### Installation Python

1. Assurez-vous d'avoir Python 3.7 ou supérieur installé

2. Créez un environnement virtuel :
```bash
python -m venv venv
```

3. Activez l'environnement virtuel :
```bash
# Sur Windows (CMD)
venv\Scripts\activate.bat

# Sur Windows (PowerShell)
venv\Scripts\Activate.ps1

# Sur Linux/Mac
source venv/bin/activate
```

4. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

1. Assurez-vous que l'environnement virtuel est activé (voir étape 3 ci-dessus)

2. Lancez le programme :
```bash
python local_ip_tray.py
```

L'icône apparaîtra dans la zone de notification en bas à droite de votre écran (près de l'horloge).

**Sur Windows :** Passez le curseur sur l'icône pour voir vos adresses IP dans le tooltip, ou faites un clic droit pour le menu.

**Sur Linux :** Faites un **clic droit sur l'icône** pour voir vos adresses IP dans le menu contextuel.

**Menu contextuel :**
- Liste de vos adresses IP locales (affichage uniquement)
- **Actualiser** : Force la mise à jour des adresses IP
- **Quitter** : Ferme l'application

## Compilation en exécutable (optionnel)

### Sur Windows

Pour créer un fichier `.exe` autonome :

1. Assurez-vous que l'environnement virtuel est activé

2. Installez PyInstaller :
```bash
pip install pyinstaller
```

3. Créez l'exécutable :
```bash
pyinstaller --onefile --windowed --icon=NONE --name=LocalIPTray local_ip_tray.py
```

4. L'exécutable sera dans le dossier `dist/LocalIPTray.exe`

### Sur Linux

Pour créer un exécutable Linux :

1. Assurez-vous que l'environnement virtuel est activé

2. Installez PyInstaller :
```bash
pip install pyinstaller
```

3. Créez l'exécutable :
```bash
pyinstaller --onefile --windowed --icon=NONE --name=LocalIPTray local_ip_tray.py
```

4. L'exécutable sera dans le dossier `dist/LocalIPTray`

## Lancer au démarrage de Windows (optionnel)

Pour que l'application se lance automatiquement au démarrage :

1. Appuyez sur `Win + R`
2. Tapez `shell:startup` et appuyez sur Entrée
3. Copiez le fichier `local_ip_tray.py` (ou `LocalIPTray.exe` si compilé) dans ce dossier
4. Créez un raccourci vers le fichier si nécessaire

## Informations techniques

- **Langage** : Python 3
- **Bibliothèques** :
  - `pystray` : Gestion de l'icône dans le system tray
  - `Pillow` : Création de l'icône graphique
  - `psutil` : Récupération des informations réseau

## Licence

Libre d'utilisation et de modification.
