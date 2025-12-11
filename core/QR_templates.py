# Fichier: QRCode_Generator/core/base_qr.py
import qrcode
from PIL import Image
import os

class BaseQR:
    def __init__(self, url, logo_path, output_path, fill_color="black"):
        """
        Classe parente générique pour tous les QR Codes.
        """
        self.url = url
        self.logo_path = logo_path
        self.output_path = output_path
        self.fill_color = fill_color

    def generate(self):
        print(f"--- ⚙️ Traitement en cours pour {self.url} ---")
        
        # 1. Configuration commune du QR Code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=2,
        )
        qr.add_data(self.url)
        qr.make(fit=True)

        # 2. Génération de l'image (La correction RGB est centralisée ici !)
        img_qr = qr.make_image(fill_color=self.fill_color, back_color="white").convert('RGB')

        # 3. Gestion du Logo
        if self.logo_path and os.path.exists(self.logo_path):
            try:
                logo = Image.open(self.logo_path)
                
                # Calculs de redimensionnement
                width_qr, height_qr = img_qr.size
                logo_size = int(width_qr / 3.5)
                logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
                
                # Création de la bordure blanche (Quiet Zone)
                border_size = 10
                bg_size = logo_size + border_size
                logo_background = Image.new('RGB', (bg_size, bg_size), 'white')

                # Centrage et collage du logo sur le fond blanc
                pos_center = (border_size // 2, border_size // 2)
                if logo.mode in ('RGBA', 'LA'):
                    logo_background.paste(logo, pos_center, logo)
                else:
                    logo_background.paste(logo, pos_center)

                # Collage final sur le QR Code
                pos_qr = ((width_qr - bg_size) // 2, (height_qr - bg_size) // 2)
                img_qr.paste(logo_background, pos_qr)
                
            except Exception as e:
                print(f"⚠️ Erreur lors du traitement du logo : {e}")
                # On continue quand même pour générer le QR sans logo si ça plante
        
        # 4. Sauvegarde sécurisée (Création du dossier si besoin)
        try:
            os.makedirs(os.path.dirname(self.output_path), exist_ok=True)
            img_qr.save(self.output_path)
            print(f"✅ Succès ! Sauvegardé sous : {self.output_path}")
            return True
        except Exception as e:
            print(f"❌ Erreur lors de la sauvegarde : {e}")
            return False
        
class GithubQR(BaseQR):
    def __init__(self, url):
        super().__init__(
            url=url,
            logo_path="./icons/github_logo.png",
            output_path="./qrcodes/qrcode_github.png",
            fill_color="black"
        )
        # On peut surcharger le message si on veut
        print("--- Initialisation GitHub ---")
        
class LinkedinQR(BaseQR):
    def __init__(self, url):
        super().__init__(
            url=url,
            logo_path="./icons/linkedin_logo.png",
            output_path="./qrcodes/qrcode_linkedin.png",
            fill_color="#0077B5" # Bleu LinkedIn
        )

class TwitterQR(BaseQR):
    def __init__(self, url):
        super().__init__(
            url=url,
            logo_path="./icons/x_logo.png",
            output_path="./qrcodes/qrcode_twitter.png",
            fill_color="black"
        )
    
class InstagramQR(BaseQR):
    def __init__(self, url):
        super().__init__(
            url=url,
            logo_path="./icons/instagram_logo.png",
            output_path="./qrcodes/qrcode_instagram.png",
            fill_color="#C13584" # Magenta Instagram
        )

class YoutubeQR(BaseQR):
    def __init__(self, url):
        super().__init__(
            url=url,
            logo_path="./icons/youtube_logo.png",
            output_path="./qrcodes/qrcode_youtube.png",
            fill_color="#FF0000" # Rouge YouTube
        )
    