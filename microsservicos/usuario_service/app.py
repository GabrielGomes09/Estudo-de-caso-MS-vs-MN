"""
╔══════════════════════════════════════════════════════════════╗
║      MICROSSERVIÇO: Usuários  (porta 5002)                   ║
║                                                              ║
║  Processo INDEPENDENTE. Gerencia usuários.                   ║
║  Outros serviços o consultam via HTTP quando necessário.     ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, jsonify

app = Flask(__name__)

_usuarios = [
    {"id": 1, "nome": "Alice Silva", "email": "alice@example.com"},
    {"id": 2, "nome": "Bob Santos", "email": "bob@example.com"},
    {"id": 3, "nome": "Carlos Oliveira", "email": "carlos@example.com"},
]

@app.get("/usuarios")
def listar():
    return jsonify(_usuarios)

@app.get("/usuarios/<int:usuario_id>")
def buscar(usuario_id):
    for u in _usuarios:
        if u["id"] == usuario_id:
            return jsonify(u)
    return jsonify({"erro": "Usuário não encontrado"}), 404

@app.get("/")
def info():
    return jsonify({
        "servico":  "Usuários",
        "porta":    5002,
        "descricao": "Gerencia usuários",
    })

if __name__ == "__main__":
    print("\n👥 Serviço de USUÁRIOS rodando em http://localhost:5002\n")
    app.run(port=5002, debug=True)
