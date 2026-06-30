import os
import shutil

def trier_dossier(chemin_dossier):
    """
    Trie les fichiers d'un dossier en fonction de leurs extensions.
    """
    # Définition des règles de tri (Extensions -> Nom du dossier)
    EXTENSIONS = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Documents': ['.pdf', '.docx', '.xlsx', '.pptx', '.txt', '.odt', '.csv'],
        'Videos': ['.mp4', '.mkv', '.avi', '.mov', '.flv'],
        'Musique': ['.mp3', '.wav', '.flac', '.aac'],
        'Archives': ['.zip', '.tar', '.gz', '.rar', '.7z'],
        'Executables': ['.exe', '.msi', '.dmg', '.iso']
    }

    # Vérifier si le dossier existe
    if not os.path.exists(chemin_dossier):
        print("Erreur : Le dossier spécifié n'existe pas.")
        return

    # Parcourir tous les éléments du dossier
    for element in os.listdir(chemin_dossier):
        chemin_element = os.path.join(chemin_dossier, element)
        
        # On ne touche qu'aux fichiers (on ignore les dossiers déjà existants)
        if os.path.isfile(chemin_element):
            # Récupérer l'extension du fichier en minuscules (ex: '.png')
            _, extension = os.path.splitext(element)
            extension = extension.lower()
            
            fichier_deplace = False
            
            # Chercher à quelle catégorie appartient l'extension
            for dossier_cible, list_ext in EXTENSIONS.items():
                if extension in list_ext:
                    # Créer le sous-dossier s'il n'existe pas encore
                    chemin_dossier_cible = os.path.join(chemin_dossier, dossier_cible)
                    os.makedirs(chemin_dossier_cible, exist_ok=True)
                    
                    # Déplacer le fichier
                    shutil.move(chemin_element, os.path.join(chemin_dossier_cible, element))
                    print(f"Déplacé : {element} -> {dossier_cible}/")
                    fichier_deplace = True
                    break
            
            # Si l'extension n'est pas répertoriée, on le met dans un dossier "Divers"
            if not fichier_deplace and extension != "":
                dossier_divers = os.path.join(chemin_dossier, "Divers")
                os.makedirs(dossier_divers, exist_ok=True)
                shutil.move(chemin_element, os.path.join(dossier_divers, element))
                print(f"Déplacé : {element} -> Divers/")

# --- Exemple d'utilisation ---
if __name__ == "__main__":
    print("--- Organisateur Automatique de Fichiers ---")
    
    # Demander à l'utilisateur le dossier à trier
    # Exemple sous Windows : C:/Users/TonNom/Downloads
    dossier_a_trier = input("Entrez le chemin complet du dossier à trier : ")
    
    trier_dossier(dossier_a_trier)
    print("\nTri terminé avec succès !")