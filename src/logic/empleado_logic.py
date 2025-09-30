from typing import Dict, Any
from bson.objectid import ObjectId
from ..dao import empleado_dao as dao

#DTO
def _to_public(doc: Dict[str, Any] | None):
    if not doc:
        return None
    return {
        "id": str(doc.get("_id")),
        "nombre": doc.get("nombre"),
        "apellido": doc.get("apellido"),
        "email": doc.get("email"),
        "puesto": doc.get("puesto"),
        "salario": float(doc.get("salario")) if doc.get("salario") is not None else None
    }

def _require(payload: Dict[str, Any], fields):
    missing = [f for f in fields if not payload.get(f)]
    if missing:
        raise ValueError(f"Faltan campos obligatorios: {', '.join(missing)}")

#CREAR EMPLEADO
def create_empleado(payload: Dict[str, Any]) -> Dict[str, Any]:
    _require(payload, ["nombre", "email"])
    doc = {
        "nombre": payload.get("nombre"),
        "apellido": payload.get("apellido"),
        "email": payload.get("email"),
        "puesto": payload.get("puesto"),
        "salario": payload.get("salario")
    }
    res = dao.insert_empleado(doc)
    created = dao.find_empleado_by_id(res.inserted_id)
    return _to_public(created)

#LISTAR EMPLEADOS
def list_empleados(puesto: str | None, page: int, per_page: int):
    query = {}
    if puesto:
        query["puesto"] = {"$regex": f"^{puesto}$", "$options": "i"}
    skip = max(0, (page - 1) * per_page)
    cur = dao.find_empleados(query, skip=skip, limit=per_page, sort=[("_id", 1)])
    items = [_to_public(d) for d in cur]
    total = dao.count_empleados(query)
    total_pages = (total + per_page - 1) // per_page
    return {"items": items, "page": page, "per_page": per_page, "total": total, "total_pages": total_pages}

#BUSCAR EMPLEADO
def get_empleado(id_str: str) -> Dict[str, Any]:
    try:
        _id = ObjectId(id_str)
    except Exception:
        raise ValueError("id inválido")
    doc = dao.find_empleado_by_id(_id)
    if not doc:
        raise LookupError("no encontrado")
    return _to_public(doc)

#ACTUALIZAR EMPLEADO
def update_empleado(id_str: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    try:
        _id = ObjectId(id_str)
    except Exception:
        raise ValueError("id inválido")
    if not payload:
        raise ValueError("sin cambios")
    res = dao.update_empleado(_id, payload)
    if res.matched_count == 0:
        raise LookupError("no encontrado")
    doc = dao.find_empleado_by_id(_id)
    return _to_public(doc)

#BORRAR EMPLEADO
def delete_empleado(id_str: str):
    try:
        _id = ObjectId(id_str)
    except Exception:
        raise ValueError("id inválido")
    res = dao.delete_empleado(_id)
    if res.deleted_count == 0:
        raise LookupError("no encontrado")

#SALARIO PROMEDIO
def salary_average():
    pipeline = [{"$group": {"_id": None, "promedio": {"$avg": "$salario"}, "count": {"$sum": 1}}}]
    agg = dao.aggregate(pipeline)
    if not agg:
        return {"promedio_salarios": 0.0, "total_empleados": 0}
    res = agg[0]
    return {"promedio_salarios": float(res.get("promedio", 0.0)), "total_empleados": int(res.get("count", 0))}
