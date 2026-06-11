# etl/config.py — connexion centrale à Supabase
from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()

# récupère les variables du fichier .env
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# crée une seule connexion réutilisable partout
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_client():
    return supabase