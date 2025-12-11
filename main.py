# main.py
# On importe la fonction depuis le dossier 'core', fichier 'QR_generator'
from core.QR_generator import App
from core.gui_app import launch_gui

if __name__ == "__main__":
    # Lancement de l'interface graphique
    launch_gui()