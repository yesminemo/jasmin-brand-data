# etl/insert_commande.py — gérer les commandes
from etl.config import get_client

def ajouter_commande(client_id, produit_id, quantite):
    sb = get_client()
    # récupère le prix du produit automatiquement
    produit = sb.table("produits").select("prix").eq("id", produit_id).execute()
    prix = produit.data[0]["prix"]
    total = prix * quantite

    data = {
        "client_id": client_id,
        "produit_id": produit_id,
        "quantite": quantite,
        "total": total,
        "statut": "en_attente"
    }
    res = sb.table("commandes").insert(data).execute()
    print(f"✓ Commande créée — Total : {total} TND")
    return res

def lire_commandes():
    sb = get_client()
    res = sb.table("commandes").select("*, clients(nom), produits(nom, prix)").execute()
    return res.data

def changer_statut(commande_id, statut):
    # statut : en_attente / confirmee / livree / annulee
    sb = get_client()
    res = sb.table("commandes").update({"statut": statut}).eq("id", commande_id).execute()
    print(f"✓ Statut mis à jour : {statut}")
    return res