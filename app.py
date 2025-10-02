from flask import Flask, request, jsonify

app = Flask(__name__)

# Configura o endpoint para aceitar todos os métodos REST.
# Usaremos /api/v1/recurso como um caminho genérico.
@app.route('/api/v1/recurso', methods=['GET', 'POST', 'PUT', 'DELETE'])
def gerenciar_recurso():
    method = request.method
    
    if method == 'GET':
        return jsonify({"status": "success", "method": "GET", "message": "Recurso recuperado com sucesso."}), 200
    
    elif method == 'POST':
        # Simula a criação de um recurso.
        return jsonify({"status": "success", "method": "POST", "message": "Recurso criado com sucesso."}), 201
        
    elif method == 'PUT':
        # Simula a atualização de um recurso.
        return jsonify({"status": "success", "method": "PUT", "message": "Recurso atualizado com sucesso."}), 200
        
    elif method == 'DELETE':
        # Simula a exclusão de um recurso.
        return jsonify({"status": "success", "method": "DELETE", "message": "Recurso excluído com sucesso."}), 204 # HTTP 204 No Content para exclusão

# Endpoint para Falha (HTTP 500)
@app.route('/fail', methods=['GET'])
def force_500():
    # Força a falha, o Flask retorna 500.
    result = 1 / 0  
    return jsonify({"status": "failure", "message": "Erro de Servidor (500) forçado."}), 500

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8080)
