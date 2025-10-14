
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

from dotenv import load_dotenv

import os
load_dotenv()

MONGO_USER =os.getenv("MONGO_USER")

MONGO_PASS = os.getenv("MONGO_PASS")

MONGO_CLUSTER_URL = os.getenv("MONGO_CLUSTER_URL")

uri = f"mongodb+srv://{MONGO_USER}:{MONGO_PASS}@{MONGO_CLUSTER_URL}/?retryWrites=true&w=majority&appName=CIS3590"

# Create a new client and connect to the server
#client = MongoClient(uri, server_api=ServerApi('1'))
client = MongoClient(uri)
# Send a ping to confirm a successful connection
try:
   # client.admin.command('ping')
    #print("Pinged your deployment. You successfully connected to MongoDB!")
    print(client)
except Exception as e:
    print(e)