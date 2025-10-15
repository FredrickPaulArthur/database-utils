**Connection String** - mongodb+srv://username:<db_password>@mflix.bsfjtil.mongodb.net/

**Seed List** - "mongodb://<username>:<db_password>ac-g9ousmt-shard-00-00.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-01.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-02.bsfjtil.mongodb.net:27017/<DATABASE>?ssl=true&replicaSet=ac-g9ousmt-shard-0&authSource=admin"

**Ranking Order**
Collection > Cluster > Table > Document(each object dict)


# CRUD Operations of MongoDB Shell

1. CREATE

mongoimport --type csv --headerline --db mflix --collection movies_initial --host "ac-g9ousmt-shard-00-00.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-01.bsfjtil.mongodb.net:27017,ac-g9ousmt-shard-00-02.bsfjtil.mongodb.net:27017" --authenticationDatabase admin --ssl --username xxxxxx --password yyyyyy --file movies_initial.csv


2. Connect to **MongoDB Compass** using the connection string.

3. Connect to MongoClient() in Python using Seed List.