import os
from pymongo import MongoClient
from dotenv import load_dotenv
load_dotenv()
from pprint import pprint

"""
    This is an ETL workflow
"""


# client = MongoClient(f"mongodb://{os.getenv('MONGODB_USERNAME')}:{os.getenv('MONGODB_PASSWORD')}@ac-g9ousmt-shard-00-00.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-01.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-02.bsfjtil.mongodb.net:27017/{os.getenv('MONGODB_DATABASE')}?ssl=true&replicaSet=ac-g9ousmt-shard-0&authSource=admin")

client = MongoClient(f"mongodb+srv://{os.getenv('MONGODB_USERNAME')}:{os.getenv('MONGODB_PASSWORD')}@{os.getenv('MONGODB_DATABASE')}.bsfjtil.mongodb.net/?authMechanism=SCRAM-SHA-1")



"""
    Using Pipelines and Aggregation to filter the Retrieval.
"""

# pipeline = [
# # Stages
#     {
#         '$group' : {        # "group" Stage
#             '_id': {"language" : "$language"},      # value of the field "language"
#             'count': {"$sum": 1}
#         }
#     },
#     {
#         '$sort': {'count' : -1}     # Descending order
#     }
# ]

# To sort by count - equivalent of the two of the above Stages
pipeline = [
    {
        '$sortByCount' : '$year'
    }
]

# Facet 
pipeline = [
    {
        '$sortByCount' : "$language"
    },
    {
        '$facet' : {
            'top language combinations' : [
                {"$limit": 100}
            ],
            'unusual combinations shared by' : [
                {'$skip': 100},
                {
                    "$bucketAuto" : {
                        'groupBy': "$count",
                        'buckets': 5,
                        'output': {
                            'language combinations': {'$sum': 1}
                        }
                    }
                }
            ]
        }
    }
]

pprint(list(client.mflix.movies_initial.aggregate(pipeline)))