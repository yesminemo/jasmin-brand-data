# etl/insert_produit.py — gérer les produits
from etl.config import get_client

def ajouter_produit(nom, categorie, prix, stock):
    sb = get_client()
    data = {
        "nom": nom,
        "categorie": categorie, # sac / porte_cle / bracelet
        "prix": prix,
        "stock": stock
    }
    res = sb.table("produits").insert(data).execute()
    print(f"✓ Produit ajouté : {nom} — {prix} TND")
    return res

def lire_produits():
    sb = get_client()
    res = sb.table("produits").select("*").execute()
    return res.data

def mettre_a_jour_stock(produit_id, nouveau_stock):
    sb = get_client()
    res = sb.table("produits").update({"stock": nouveau_stock}).eq("id", produit_id).execute()
    print(f"✓ Stock mis à jour")
    return res