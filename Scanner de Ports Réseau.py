import asyncio
import socket
from datetime import datetime

# Dictionnaire des ports courants pour afficher leur utilité
PORTS_CONNUS = {
    21: "FTP (Transfert de fichiers)",
    22: "SSH (Connexion sécurisée)",
    23: "Telnet (Non sécurisé)",
    25: "SMTP (Envoi d'e-mails)",
    53: "DNS (Résolution de noms)",
    80: "HTTP (Site web non sécurisé)",
    110: "POP3 (Réception d'e-mails)",
    443: "HTTPS (Site web sécurisé)",
    445: "SMB (Partage de fichiers Windows)",
    3389: "RDP (Bureau à distance Windows)"
}

async def scanner_un_port(cible, port):
    """
    Tente de se connecter à un port spécifique sur la cible.
    """
    try:
        # Ouvre une connexion asynchrone avec un temps d'attente max (timeout) de 1 seconde
        connexion = asyncio.open_connection(cible, port)
        _reader, writer = await asyncio.wait_for(connexion, timeout=1.0)
        
        # Si on arrive ici, le port est ouvert !
        service = PORTS_CONNUS.get(port, "Service inconnu")
        print(f"🔓 Port {port:<5} [OUVERT] -> {service}")
        
        writer.close()
        await writer.wait_closed()
        return port
    except (asyncio.TimeoutError, ConnectionRefusedError, OSError):
        # Le port est fermé ou ne répond pas
        return None

async def lancer_le_scan(cible, ports_a_scanner):
    """
    Gère le scan de tous les ports en parallèle.
    """
    print(f"\n⚡ Lancement du scan sur la cible : {cible}")
    print(f"📅 Début : {datetime.now().strftime('%d/%m/%Y à %H:%M:%S')}")
    print("-" * 50)

    # Création de la liste des tâches asynchrones
    taches = [scanner_un_port(cible, port) for port in ports_a_scanner]
    
    # Exécution simultanée de toutes les tâches
    await asyncio.gather(*taches)
    
    print("-" * 50)
    print("✅ Scan terminé.")

if __name__ == "__main__":
    print("--- 🛰️ Scanner de Ports Réseau Ultra-Rapide ---")
    
    # Demander la cible (ex: localhost, 192.168.1.1 ou google.com)
    adresse_cible = input("Entrez l'adresse IP ou le nom de domaine à scanner : ")
    
    if not adresse_cible:
        adresse_cible = "127.0.0.1" # Cible par défaut : votre propre PC
        
    # Liste des ports à tester (ici, les principaux ports de 1 à 1024 + le RDP)
    liste_ports = list(range(1, 1025)) + [3389]
    
    # Lancement de la boucle asynchrone
    asyncio.run(lancer_le_scan(adresse_cible, liste_ports))