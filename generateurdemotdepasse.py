import random
import string

def generer_mot_de_passe(longueur=16):
    """
    Génère un mot de passe aléatoire et sécurisé.
    """
    # Définition des catégories de caractères
    minuscules = string.ascii_lowercase
    majuscules = string.ascii_uppercase
    chiffres = string.digits
    symboles = string.punctuation # Contient !, @, #, $, %, etc.

    # On combine tous les caractères autorisés
    tous_les_caracteres = minuscules + majuscules + chiffres + symboles

    # Assurer que le mot de passe contient au moins un caractère de chaque type
    mot_de_passe = [
        random.choice(minuscules),
        random.choice(majuscules),
        random.choice(chiffres),
        random.choice(symboles)
    ]

    # Remplir le reste de la longueur demandée de manière aléatoire
    mot_de_passe += [random.choice(tous_les_caracteres) for _ in range(longueur - 4)]

    # Mélanger le résultat pour éviter que les 4 premiers caractères suivent toujours le même ordre
    random.shuffle(mot_de_passe)

    # Convertir la liste en chaîne de caractères
    return "".join(mot_de_passe)

# --- Exemple d'utilisation ---
if __name__ == "__main__":
    print("--- Générateur de Mots de Passe Sécurisés ---")
    
    # Génère un mot de passe par défaut de 16 caractères
    password_secu = generer_mot_de_passe(16)
    
    print(f"Votre mot de passe sécurisé : {password_secu}")