# etl/seed_data.py — insère des données de test réalistes
from etl.insert_client import ajouter_client
from etl.insert_produit import ajouter_produit
from etl.insert_commande import ajouter_commande

def seed():
    print("--- Insertion produits Jasmin Brand ---")
    ajouter_produit("Sac Cristal Rose", "sac", 180.0, 5)
    ajouter_produit("Sac Cristal Noir", "sac", 195.0, 3)
    ajouter_produit("Porte-clé Cristal", "porte_cle", 35.0, 20)
    ajouter_produit("Mini Sac Soirée", "sac", 150.0, 4)

    print("--- Insertion clients ---")
    ajouter_client("Sarra B.", "0021655000001", "Sfax", 24, "instagram")
    ajouter_client("Ines M.", "0021622000002", "Tunis", 28, "instagram")
    ajouter_client("Rim K.", "0021698000003", "Sousse", 22, "tiktok")
    ajouter_client("Amira T.", "0021650000004", "Tunis", 31, "bouche_a_oreille")
    ajouter_client("Mariem S.", "0021625000005", "Sfax", 19, "instagram")

    print("--- Insertion commandes ---")
    ajouter_commande(1, 1, 1) # Sarra → Sac Rose
    ajouter_commande(2, 1, 1) # Ines → Sac Rose
    ajouter_commande(3, 3, 2) # Rim → 2 Porte-clés
    ajouter_commande(4, 2, 1) # Amira → Sac Noir
    ajouter_commande(5, 4, 1) # Mariem → Mini Sac

    print("✅ Seed terminé — données Jasmin Brand insérées !")

if __name__ == "__main__":
    seed()