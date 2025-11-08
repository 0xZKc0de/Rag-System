import os 
from dotenv import load_dotenv


load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

DATA_DIR_PATH = "./data" 

VECTOR_STORE_PATH = "./vector_store"

EMBED_MODEL_NAME = "this is just for test"

CHUNK_SIZE = 512

CHUNK_OVERLAP = 50