from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/usuarios')
def lista_usuarios():
    mis_usuarios = ["Adrian", "Luis", "Martinez", "Jose"] 
    return render_template('usuarios.html', lista_nombres=mis_usuarios)

if __name__ == "__main__":
    app.run(debug=True)

    