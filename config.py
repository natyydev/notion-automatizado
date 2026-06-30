#Importações 
from notion_client import Client
from dotenv import load_dotenv
import os

#Verificando se ta conectando a API
load_dotenv()

notion = Client(
    auth=os.getenv("NOTION_API_KEY")
)

CLIENTES_D8 = os.getenv("CLIENTES_D8")
CALENDARIO_D8 = os.getenv("CALENDARIO_D8")