from flask  import Flask
from flasgger import Swagger
from routes.clientes_routes import clientes_bp

app = Flask(__name__)

app.register_blueprint(clientes_bp, url_prefix = "/api/clientes")

swagger = Swagger(app)

if __name__ == "__main__":
    app.run(debug=True)


# Ejemplo de endpoint: http://127.0.0.1:5000//api/clientes/actualizar       