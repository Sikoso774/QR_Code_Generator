# Fichier: QRCode_Generator/core/gui_app.py
import customtkinter as ctk
from PIL import Image
import os
import random
import string
from tkinter import filedialog # Indispensable pour ouvrir l'explorateur de fichiers
from core.QR_templates import GithubQR, LinkedinQR, InstagramQR, YoutubeQR, TwitterQR

# Configuration du thème
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class QRGui(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Configuration de la fenêtre ---
        self.title("Générateur QR Code Ultime")
        self.geometry("500x750") # J'ai agrandi un peu pour la nouvelle option
        self.resizable(False, False)

        # --- Titre ---
        self.label_title = ctk.CTkLabel(
            self, 
            text="GÉNÉRATEUR DE QR CODES", 
            font=("Roboto Medium", 24)
        )
        self.label_title.pack(pady=20)

        # --- Zone de saisie URL ---
        self.entry_url = ctk.CTkEntry(
            self, 
            placeholder_text="Collez votre URL ici (https://...)", 
            width=400,
            height=40
        )
        self.entry_url.pack(pady=10)

        # --- Menu déroulant pour le choix du réseau ---
        self.network_option = ctk.CTkOptionMenu(
            self,
            values=["GitHub", "LinkedIn", "Instagram", "YouTube", "X (Twitter)"],
            width=200,
            height=35,
            fg_color="#1F6AA5" 
        )
        self.network_option.set("GitHub") 
        self.network_option.pack(pady=10)

        # --- NOUVEAU : Switch pour choisir un dossier personnalisé ---
        self.save_location_var = ctk.StringVar(value="default") 
        self.switch_save = ctk.CTkSwitch(
            self, 
            text="Choisir un dossier de sauvegarde spécifique",
            command=self.toggle_save_option,
            onvalue="custom",
            offvalue="default",
            variable=self.save_location_var
        )
        self.switch_save.pack(pady=10)

        # --- Label pour afficher le chemin choisi (caché par défaut) ---
        self.lbl_path = ctk.CTkLabel(self, text="Dossier par défaut : ./qrcodes/", text_color="gray", font=("Arial", 10))
        self.lbl_path.pack(pady=5)
        
        # Variable pour stocker le chemin choisi
        self.custom_path = None 

        # --- Bouton Générer ---
        self.btn_generate = ctk.CTkButton(
            self,
            text="Générer le QR Code",
            command=self.generate_qr,
            width=200,
            height=40,
            font=("Roboto Medium", 14),
            fg_color="#2CC985", 
            hover_color="#26A46D"
        )
        self.btn_generate.pack(pady=20)

        # --- Zone de notification ---
        self.lbl_status = ctk.CTkLabel(self, text="", text_color="gray")
        self.lbl_status.pack(pady=5)

        # --- Zone d'affichage de l'image ---
        self.image_frame = ctk.CTkFrame(self, width=300, height=300)
        self.image_frame.pack(pady=10)
        self.preview_label = ctk.CTkLabel(self.image_frame, text="Aperçu ici")
        self.preview_label.place(relx=0.5, rely=0.5, anchor="center")

    def toggle_save_option(self):
        """Active ou désactive le choix du dossier."""
        if self.save_location_var.get() == "custom":
            # Ouvrir la boîte de dialogue pour choisir un dossier
            directory = filedialog.askdirectory()
            if directory:
                self.custom_path = directory
                self.lbl_path.configure(text=f"📂 Dossier : {directory}")
            else:
                # Si l'utilisateur annule, on remet le switch sur off
                self.switch_save.deselect()
                self.custom_path = None
                self.lbl_path.configure(text="Dossier par défaut : ./qrcodes/")
        else:
            self.custom_path = None
            self.lbl_path.configure(text="Dossier par défaut : ./qrcodes/")

    def generate_random_filename(self, network_name):
        """Génère un nom de fichier unique : qrcode_github_a7f2.png"""
        # Génère 4 caractères aléatoires
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
        # Nettoyage du nom du réseau pour le fichier (ex: "X (Twitter)" -> "twitter")
        clean_name = network_name.lower().replace(" ", "").replace("(", "").replace(")", "").replace("x", "")
        if "twitter" in clean_name: clean_name = "twitter"
        
        return f"qrcode_{clean_name}_{random_suffix}.png"

    def generate_qr(self):
        """Action déclenchée par le bouton."""
        url = self.entry_url.get().strip()
        choice = self.network_option.get()

        # Validation
        if not url:
            self.lbl_status.configure(text="⚠️ L'URL ne peut pas être vide !", text_color="#FF5555")
            return
        if not url.startswith("http"):
            self.lbl_status.configure(text="⚠️ L'URL doit commencer par http:// ou https://", text_color="#FF5555")
            return

        self.lbl_status.configure(text="⏳ Génération en cours...", text_color="white")
        self.update()

        try:
            generator = None
            
            # Instanciation dynamique
            if choice == "GitHub": generator = GithubQR(url)
            elif choice == "LinkedIn": generator = LinkedinQR(url)
            elif choice == "Instagram": generator = InstagramQR(url)
            elif choice == "YouTube": generator = YoutubeQR(url)
            elif choice == "X (Twitter)": generator = TwitterQR(url)

            if generator:
                # --- LOGIQUE DE SAUVEGARDE MODIFIÉE ---
                
                # 1. Génération du nom aléatoire
                filename = self.generate_random_filename(choice)
                
                # 2. Détermination du chemin complet
                if self.custom_path:
                    # Si l'utilisateur a choisi un dossier via le switch
                    full_save_path = os.path.join(self.custom_path, filename)
                else:
                    # Sinon, on utilise le chemin par défaut défini dans la classe (./qrcodes/)
                    # Mais on veut quand même le nom aléatoire !
                    # On va donc écraser le output_path de l'objet
                    full_save_path = os.path.join("./qrcodes", filename)

                # On force le nouveau chemin dans l'objet générateur
                generator.output_path = full_save_path

                # 3. Lancement de la génération
                if generator.generate():
                    self.lbl_status.configure(text=f"✅ Sauvegardé : {filename}", text_color="#2CC985")
                    self.display_image(full_save_path)
                else:
                    self.lbl_status.configure(text="❌ Erreur génération.", text_color="#FF5555")

        except Exception as e:
            self.lbl_status.configure(text=f"❌ Erreur critique : {e}", text_color="#FF5555")
            print(e)

    def display_image(self, image_path):
        """Affiche le QR Code généré."""
        if os.path.exists(image_path):
            pil_image = Image.open(image_path)
            my_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(250, 250))
            self.preview_label.configure(image=my_image, text="")
            self.preview_label.image = my_image

def launch_gui():
    app = QRGui()
    app.mainloop()

if __name__ == "__main__":
    launch_gui()