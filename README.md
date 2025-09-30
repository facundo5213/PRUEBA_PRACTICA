# PeopleFlow  (Flask + MongoDB + Entorno .venv)

Estructura por capas
    DAO (Base de datos)
    Logic (Logica de Negocio)

## Correr
pip install -r requirements.txt
python app.py


## Endpoints
- POST /api/empleados
- GET  /api/empleados?puesto=...&page=1&per_page=10
- GET  /api/empleados/{id}
- PUT  /api/empleados/{id}
- DELETE /api/empleados/{id}
- GET  /api/reportes/promedio-salarios
