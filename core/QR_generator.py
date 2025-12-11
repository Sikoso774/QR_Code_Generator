from core.QR_templates import *

class App:
     
    def launch_app():
        """
        Fonction principale qui gère l'interface console (CLI).
        C'est le chef d'orchestre du programme.
        """
        print("\n========================================")
        print("   GÉNÉRATEUR DE QR CODES ULTIME")
        print("==========================================")

        try:
            while True:
                print("\n--- MENU ---")
                print("1. GitHub    (Noir)")
                print("2. LinkedIn  (Bleu)")
                print("3. Instagram (Magenta)")
                print("4. YouTube   (Rouge)")
                print("5. X/Twitter (Noir)")
                print("6. Quitter")
                
                choix = input("\nVotre choix (1-6) : ").strip()
                
                if choix == "6":
                    print("👋 Fermeture du programme. À bientôt !")
                    break

                # Saisie de l'URL
                url = input("Entrez l'URL du profil : ").strip()
                # Petite validation pour éviter les erreurs
                if not url.startswith("http"):
                    print("⚠️  L'URL doit commencer par http:// ou https://")
                    continue

                # Routage dynamique vers la bonne classe
                # On instancie la classe et on génère immédiatement
                if choix == "1":
                    GithubQR(url).generate()
                elif choix == "2":
                    LinkedinQR(url).generate()
                elif choix == "3":
                    InstagramQR(url).generate()
                elif choix == "4":
                    YoutubeQR(url).generate()
                elif choix == "5":
                    TwitterQR(url).generate()
                else:
                    print("⚠️  Choix invalide, veuillez réessayer.")
                    
        except KeyboardInterrupt:
            print("\n\n🛑 Arrêt forcé (CTRL+C). Au revoir !")
        except Exception as e:
            print(f"❌ Une erreur inattendue est survenue : {e}")

# Ce bloc permet de tester le menu directement en lançant ce fichier
if __name__ == "__main__":
    app = App.launch_app()