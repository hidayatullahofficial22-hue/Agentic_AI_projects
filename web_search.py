from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()
import os

client = TavilyClient(api_key=os.getenv('Tavily_API_Key'))

def web_search(query:str)->dict:
    resp = client.search(
        query=query,
        max_results=3
    )
    return resp

