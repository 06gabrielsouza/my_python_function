# app.py
import os
from flask import Flask, jsonify, request

# A função que contém a lógica de negócio
def function_logic(data):
    """Simula o processamento de dados."""
    if not data or data.lower() == 'nenhum dado':
        return "Erro: Nenhum dado fornecido ou inválido.", 400
    
    # Simulação de processamento: inverte a string e a coloca em maiúsculas
    processed_data = data.upper()[::-1]
    return processed_data, 200

# Inicialização do aplicativo Flask
app = Flask(__name__)

# Define a porta de execução, lendo da variável de ambiente PORT (necessário para PaaS)
PORT = int(os.environ.get('PORT', 5000))

@app.route('/')
def home():
    """Endpoint de saúde/boas-vindas."""
    return jsonify({
        "status": "online",
        "message": "A Function Python está rodando. Use o endpoint /processar?input=SEU_DADO"
    }), 200

@app.route('/processar', methods=['GET'])
def process_data():
    """Endpoint que atua como a nossa 'Function'."""
    # Obtém o parâmetro 'input' da query string (ex: /processar?input=teste)
    input_data = request.args.get('input', default='Nenhum dado', type=str)
    
    # Chama a lógica da Function
    result, status_code = function_logic(input_data)
    
    # Retorna a resposta em formato JSON
    return jsonify({
        "status": "success" if status_code == 200 else "error",
        "input_received": input_data,
        "processed_result": result
    }), status_code

if __name__ == '__main__':
    # Este bloco é apenas para testes locais
    app.run(host='0.0.0.0', port=PORT, debug=True)
