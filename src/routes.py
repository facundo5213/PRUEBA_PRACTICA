from flask import Blueprint, request
from pymongo.errors import DuplicateKeyError
from .logic import empleado_logic as logic

api_bp = Blueprint("api", __name__)

def _pg():
    try:
        page = int(request.args.get("page", 1))
    except ValueError:
        page = 1
    try:
        per_page = int(request.args.get("per_page", 10))
    except ValueError:
        per_page = 10
    return max(1, page), max(1, min(per_page, 100))


@api_bp.post("/empleados")
def crear_empleado():
    """
    Crear empleado
    ---
    tags:
      - Empleados
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nombre
            - email
          properties:
            nombre:
              type: string
              example: "Ada"
            apellido:
              type: string
              example: "Lovelace"
            email:
              type: string
              example: "ada@example.com"
            puesto:
              type: string
              example: "Engineer"
            salario:
              type: number
              example: 1000
    responses:
      201:
        description: Creado
      400:
        description: Faltan campos / inválido
      409:
        description: Email duplicado
    """
    payload = request.get_json(silent=True) or {}
    try:
        created = logic.create_empleado(payload)
        return created, 201
    except ValueError as e:
        return {"message": str(e)}, 400
    except DuplicateKeyError:
        return {"message": "email ya existe"}, 409


@api_bp.get("/empleados")
def listar_empleados():
    """
    Listar empleados
    ---
    tags:
      - Empleados
    parameters:
      - name: puesto
        in: query
        type: string
        description: Filtrar por puesto
      - name: page
        in: query
        type: integer
        default: 1
      - name: per_page
        in: query
        type: integer
        default: 10
    responses:
      200:
        description: OK
    """
    puesto = request.args.get("puesto")
    page, per_page = _pg()
    return logic.list_empleados(puesto, page, per_page)


@api_bp.get("/empleados/<id>")
def obtener_empleado(id):
    """
    Obtener empleado por id
    ---
    tags:
      - Empleados
    parameters:
      - name: id
        in: path
        required: true
        type: string
    responses:
      200:
        description: OK
      400:
        description: id inválido
      404:
        description: no encontrado
    """
    try:
        return logic.get_empleado(id)
    except ValueError as e:
        return {"message": str(e)}, 400
    except LookupError as e:
        return {"message": str(e)}, 404


@api_bp.put("/empleados/<id>")
def actualizar_empleado(id):
    """
    Actualizar empleado
    ---
    tags:
      - Empleados
    parameters:
      - name: id
        in: path
        required: true
        type: string
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nombre:
              type: string
            apellido:
              type: string
            email:
              type: string
            puesto:
              type: string
            salario:
              type: number
    responses:
      200:
        description: OK
      400:
        description: id inválido / sin cambios
      404:
        description: no encontrado
      409:
        description: email duplicado
    """
    payload = request.get_json(silent=True) or {}
    try:
        return logic.update_empleado(id, payload)
    except ValueError as e:
        return {"message": str(e)}, 400
    except LookupError as e:
        return {"message": str(e)}, 404
    except DuplicateKeyError:
        return {"message": "email ya existe"}, 409


@api_bp.delete("/empleados/<id>")
def eliminar_empleado(id):
    """
    Eliminar empleado
    ---
    tags:
      - Empleados
    parameters:
      - name: id
        in: path
        required: true
        type: string
    responses:
      204:
        description: Eliminado
      400:
        description: id inválido
      404:
        description: no encontrado
    """
    try:
        logic.delete_empleado(id)
        return ("", 204)
    except ValueError as e:
        return {"message": str(e)}, 400
    except LookupError as e:
        return {"message": str(e)}, 404


@api_bp.get("/reportes/promedio-salarios")
def promedio_salarios():
    """
    Promedio de salarios
    ---
    tags:
      - Reportes
    responses:
      200:
        description: OK
    """
    return logic.salary_average()
