import os
from flask import Flask
from flasgger import Swagger
from src.db import init_db
from src.routes import api_bp

def create_app():
    app = Flask(__name__)
    app.config["SWAGGER"] = {"title": "PeopleFlow"}
    Swagger(app)
    init_db(app)
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.get("/")
    def root():
        return {"docs": "/apidocs/"}
    return app

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
