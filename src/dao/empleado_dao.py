from typing import Dict, Any, List, Tuple
from bson.objectid import ObjectId
from .. import db 
def _col():
    c = db.col
    if c is None:
        raise RuntimeError("No se reconocio la BD")
    return c

def insert_empleado(doc: Dict[str, Any]):
    return _col().insert_one(doc)

def find_empleados(query: Dict[str, Any], skip: int = 0, limit: int = 0, sort: List[Tuple[str, int]] = None):
    cur = _col().find(query)
    if sort:
        cur = cur.sort(sort)
    if skip:
        cur = cur.skip(skip)
    if limit:
        cur = cur.limit(limit)
    return cur

def count_empleados(query: Dict[str, Any]) -> int:
    return _col().count_documents(query)

def find_empleado_by_id(_id: ObjectId):
    return _col().find_one({"_id": _id})

def update_empleado(_id: ObjectId, update_doc: Dict[str, Any]):
    return _col().update_one({"_id": _id}, {"$set": update_doc})

def delete_empleado(_id: ObjectId):
    return _col().delete_one({"_id": _id})

def aggregate(pipeline):
    return list(_col().aggregate(pipeline))
