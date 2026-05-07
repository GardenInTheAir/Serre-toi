import os
from supabase import create_client, Client
from dotenv import load_dotenv

# load variables from .env file
load_dotenv()

def get_client() -> Client:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    if not url or not key :
       raise RuntimeError("\( ㅠ.ㅠ)\ An error occurred while connecting to Supabase. Missing url or key to supabase in env vars")

    supabase: Client = create_client(url, key)
    print(f"Connection successful to Supabase !!! /( ^.^) / ")
    
    return supabase