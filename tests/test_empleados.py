
def test_crud_flow(client):
    # Crear
    rv = client.post("/api/empleados", json={
        "nombre": "Ada",
        "apellido": "Lovelace",
        "email": "ada@example.com",
        "puesto": "Engineer",
        "salario": 1000
    })
    assert rv.status_code == 201
    body = rv.get_json()
    assert body["nombre"] == "Ada"
    assert body["apellido"] == "Lovelace"
    emp_id = body["id"]

    # Duplicado de email
    rv_dup = client.post("/api/empleados", json={
        "nombre": "Otra",
        "apellido": "Persona",
        "email": "ada@example.com",
        "puesto": "Engineer",
        "salario": 500
    })
    assert rv_dup.status_code == 409

    # Obtener por id
    rv_get = client.get(f"/api/empleados/{emp_id}")
    assert rv_get.status_code == 200
    assert rv_get.get_json()["email"] == "ada@example.com"

    # Listar con filtro
    rv_list = client.get("/api/empleados?puesto=Engineer&page=1&per_page=10")
    assert rv_list.status_code == 200
    lst = rv_list.get_json()
    assert lst["total"] == 1
    assert len(lst["items"]) == 1

    # Actualizar
    rv_upd = client.put(f"/api/empleados/{emp_id}", json={"salario": 1200})
    assert rv_upd.status_code == 200
    assert rv_upd.get_json()["salario"] == 1200.0

    # Reporte
    rv_rep = client.get("/api/reportes/promedio-salarios")
    assert rv_rep.status_code == 200
    rep = rv_rep.get_json()
    assert rep["promedio_salarios"] == 1200.0
    assert rep["total_empleados"] == 1

    # Borrar
    rv_del = client.delete(f"/api/empleados/{emp_id}")
    assert rv_del.status_code == 204

    # Ya no existe
    rv_get2 = client.get(f"/api/empleados/{emp_id}")
    assert rv_get2.status_code == 404


def test_invalid_id_and_no_changes(client):
    # ID inválido
    assert client.get("/api/empleados/notanid").status_code == 400
    assert client.put("/api/empleados/notanid", json={"salario": 1}).status_code == 400
    assert client.delete("/api/empleados/notanid").status_code == 400

    # Crear uno válido
    rv = client.post("/api/empleados", json={
        "nombre": "Grace",
        "apellido": "Hopper",
        "email": "grace@example.com",
        "puesto": "Engineer",
        "salario": 900
    })
    assert rv.status_code == 201
    emp_id = rv.get_json()["id"]

