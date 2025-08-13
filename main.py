import os
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# 1 - Carregar variáveis de ambiente
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

# 2 - Conectar ao Supabase
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def buscar_contatos():
    """Busca os contatos no Supabase."""
    try:
        response = supabase.table("contatos").select("*").execute()
        return response.data
    except Exception as e:
        print(f"Erro ao buscar contatos: {e}")
        return []

def enviar_mensagem(telefone, nome):
    """Envia mensagem personalizada pela Z-API."""
    try:
        url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"
        payload = {
            "phone": telefone,
            "message": f"Olá {nome}, tudo bem com você?"
        }
        r = requests.post(url, json=payload)
        if r.status_code == 200:
            print(f"Mensagem enviada para {nome} ({telefone})")
        else:
            print(f"Falha ao enviar para {nome}: {r.text}")
    except Exception as e:
        print(f"Erro ao enviar mensagem: {e}")

def main():
    contatos = buscar_contatos()
    if not contatos:
        print("Nenhum contato encontrado.")
        return
    
    for contato in contatos[:3]:
        enviar_mensagem(contato["telefone"], contato["nome"])

if __name__ == "__main__":
    main()
