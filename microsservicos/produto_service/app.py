"""
╔══════════════════════════════════════════════════════════════╗
║      MICROSSERVIÇO: Produtos  (porta 5001)                   ║
║                                                              ║
║  Processo INDEPENDENTE. Gerencia produtos e estoque.         ║
║  Outros serviços o consultam via HTTP quando necessário.     ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

_produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3000.00, "estoque": 10},
    {"id": 2, "nome": "Mouse", "preco": 50.00, "estoque": 100},
    {"id": 3, "nome": "Teclado", "preco": 150.00, "estoque": 50},
]

@app.get("/produtos")
def listar():
    return jsonify(_produtos)

@app.get("/produtos/<int:produto_id>")
def buscar(produto_id):
    for p in _produtos:
        if p["id"] == produto_id:
            return jsonify(p)
    return jsonify({"erro": "Produto não encontrado"}), 404

@app.post("/produtos/<int:produto_id>/reduzir-estoque")
def reduzir_estoque(produto_id):
    dados = request.get_json()
    quantidade = dados.get("quantidade", 1)
    
    for p in _produtos:
        if p["id"] == produto_id:
            if p["estoque"] < quantidade:
                return jsonify({"erro": "Estoque insuficiente"}), 400
            p["estoque"] -= quantidade
            return jsonify({"mensagem": "Estoque reduzido", "novo_estoque": p["estoque"]})
    
    return jsonify({"erro": "Produto não encontrado"}), 404

@app.get("/")
def info():
    return jsonify({
        "servico":  "Produtos",
        "porta":    5001,
        "descricao": "Gerencia produtos e estoque",
    })

if __name__ == "__main__":
    print("\n📦 Serviço de PRODUTOS rodando em http://localhost:5001\n")
    app.run(port=5001, debug=True)
