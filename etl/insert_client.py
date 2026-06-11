# etl/insert_client.py — ajouter et lire les clients
from etl.config import get_client

def ajouter_client(nom, telephone, ville, age, canal):
    """Ajoute un client dans Supabase"""
    sb = get_client()
    data = {
        "nom": nom,
        "telephone": telephone,
        "ville": ville.strip().capitalize(), # sfax → Sfax
        "age": age,
        "canal": canal # instagram / bouche_a_oreille / tiktok
    }
    res = sb.table("clients").insert(data).execute()
    print(f"✓ Client ajouté : {nom}")
    return res

def lire_clients():
    """Retourne tous les clients"""
    sb = get_client()
    res = sb.table("clients").select("*").execute()
    print(f"Total clients : {len(res.data)}")
    return res.data