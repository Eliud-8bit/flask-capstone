from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello World"

@app.route("/API")
def home():
    return "Hola, bienvenido a mi API!"


@app.route("/saludo", methods=["POST"])
def saludo():
    data = request.json
    nombre = data.get("nombre", "Usuario")
    return f"Hola!, {nombre}!"

@app.route("/info", methods=["GET"])
def info():
    return("Flask es un microframework web ligero para Python, ideal para principiantes por su simplicidad y flexibilidad."
    " Permite crear aplicaciones web, APIs y microservicios rápidamente sin imponer una estructura rígida. ")


@app.route("/mensaje", methods=["POST"])
def mensaje():
    data = request.get_json()
    if not data or "texto" not in data:
        return ({"error": "Por favor envía un mensaje en formato JSON con la clave 'texto'"}), 400
    mensaje_recibido = data["texto"]
    respuesta = f"¡Mensaje recibido! Dijiste: '{mensaje_recibido}'"
    return({"respuesta": respuesta})



#Leccion 3

# Lista en memoria para almacenar usuarios
usuarios = []


# GET /informacion
# Endpoint de información del sistema

@app.route("/informacion", methods=["GET"])
def informacion():
    return {
        "sistema": "API Gestión de Usuarios",
        "descripcion": "Sistema básico para crear y listar usuarios",
        "endpoints": [
            "GET /informacion",
            "POST /crear_usuario",
            "GET /usuarios"
        ]
    }


# POST /crear_usuario
# Crea un usuario nuevo
@app.route("/crear_usuario", methods=["POST"])
def crear_usuario():
    data = request.get_json()

    # Validación de datos
    if not data or "nombre" not in data or "correo" not in data:
        return {"error": "Debes enviar 'nombre' y 'correo' en formato JSON"}, 400

    # Crear usuario y agregarlo a la lista
    nuevo_usuario = {
        "nombre": data["nombre"],
        "correo": data["correo"]
    }
    usuarios.append(nuevo_usuario)

    return {
        "mensaje": "Usuario creado correctamente",
        "usuario": nuevo_usuario
    }, 201  # Código HTTP 201 = creado


# GET /usuarios
# Devuelve todos los usuarios

@app.route("/usuarios", methods=["GET"])
def obtener_usuarios():
    return {
        "total_usuarios": len(usuarios),
        "usuarios": usuarios
    }

if __name__ == "__main__":
    app.run(debug=True)