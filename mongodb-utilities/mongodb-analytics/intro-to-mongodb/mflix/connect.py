import os
from pymongo import MongoClient
from dotenv import load_dotenv
from pprint import pprint
load_dotenv()

client = MongoClient(f"mongodb://{os.getenv("MONGODB_USERNAME")}:{os.getenv("MONGODB_PASSWORD")}@ac-g9ousmt-shard-00-00.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-01.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-02.bsfjtil.mongodb.net:27017/{os.getenv("MONGODB_DATABASE")}?ssl=true&replicaSet=ac-g9ousmt-shard-0&authSource=admin")

mflix_client = client.mflix.__dict__["_client"]
print(mflix_client)