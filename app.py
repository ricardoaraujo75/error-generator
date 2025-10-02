from flask import Flask, jsonify

app = Flask(__name__)

# Endpoint para Sucesso (HTTP 200)
@app.route('/', methods=['GET'])
def hello_world():
    # Retorna uma resposta JSON simples com status 200 OK
    return jsonify({"status": "success", "message": "Hello from OpenShift, everything is great!"}), 200

# Endpoint para Falha (HTTP 500)
@app.route('/fail', methods=['GET'])
def force_500():
    # Força uma divisão por zero. O Flask captura a exceção
    # e retorna um erro 500 Internal Server Error.
    result = 1 / 0  
    return jsonify({"status": "failure", "message": "You shouldn't see this."}), 500

if __name__ == '__main__':
    # Roda a aplicação na porta 8080 (padrão para o OpenShift)
    app.run(debug=False, host='0.0.0.0', port=8080)
