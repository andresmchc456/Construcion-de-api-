from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def root():
    return "home"

@app.route("/users/<int:user_id>")
def get_user(user_id):
    user = {'id': user_id, 'name': 'test', 'telefono': "321-789-790"}
    query = request.args.get("query")
    
    if query:
        user["query"] = query
        
    return jsonify(user), 200

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    data['status'] = "user created"
    return jsonify(data), 201

if __name__ == '__main__':
    app.run(debug=True)

"""
Get: Se utiliza para solicitar datos de un recurso específico. 
post: Se utiliza para enviar datos a un servidor para crear o actualizar un recurso.
put: Se utiliza para actualizar completamente un recurso existente o crear uno nuevo si no existe.
delete: Se utiliza para eliminar un recurso específico.
"""