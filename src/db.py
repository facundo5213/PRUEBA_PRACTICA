import os
from pymongo import MongoClient, ASCENDING

client = None
col = None

#CONEXIÓN
def init_db(app):
    global client, col
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    dbname = os.getenv("MONGO_DB", "peopleflow")
    client = MongoClient(uri)
    db = client[dbname]
    col = db.empleados
    col.create_index([("email", ASCENDING)], unique=True, name="uq_email")
    col.create_index([("puesto", ASCENDING)], name="ix_puesto")

    app.config["DB_COL"] = col
