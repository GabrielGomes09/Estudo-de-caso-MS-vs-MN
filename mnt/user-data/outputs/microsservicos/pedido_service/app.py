"""
╔══════════════════════════════════════════════════════════════╗
║         MICROSSERVIÇO: Pedidos  (porta 5003)                 ║
║                                                              ║
║  Processo INDEPENDENTE. Para criar um pedido, precisa        ║
║  se comunicar com Produtos (5001) e Usuários (5002) via HTTP.║
║                                                              ║
║  ⚠️  PONTO CHAVE DA DEMO: veja como a comunicação entre      ║
║  serviços agora é uma chamada HTTP — não um import Python!   ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, jsonify, request
import requests  # comunicação HTTP com outros serviços

app = Flask(__name__)

# URLs dos outros serviços — em produção viriam de variáveis de ambiente
PRODUTO_SERVICE_URL = "http://localhost:5001"
USUARIO_SERVICE_URL = "http://localhost:5002"

_pedidos = []
_proximo_id = 1

@app.get("/pedidos")
def listar():
    return jsonify(_pedidos)

@app.post("/pedidos")
def criar_pedido():
    global _proximo_id
    dados = request.get_json()
    usuario_id = dados.get("usuario_id")
    produto_id = dados.get("produto_id")
    quantidade = dados.get("quantidade", 1)

    # ── Passo 1: validar usuário via HTTP ──────────────────────
    try:
        resp_usuario = requests.get(f"{USUARIO_SERVICE_URL}/usuarios/{usuario_id}", timeout=3)
    except requests.ConnectionError:
        return jsonify({"erro": "Serviço de Usuários indisponível"}), 503

    if resp_usuario.status_code == 404:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    usuario = resp_usuario.json()

    # ── Passo 2: validar produto via HTTP ──────────────────────
    try:
        resp_produto = requests.get(f"{PRODUTO_SERVICE_URL}/produtos/{produto_id}", timeout=3)
    except requests.ConnectionError:
        return jsonify({"erro": "Serviço de Produtos indisponível"}), 503

    if resp_produto.status_code == 404:
        return jsonify({"erro": "Produto não encontrado"}), 404

    produto = resp_produto.json()

    # ── Passo 3: reduzir estoque via HTTP ──────────────────────
    try:
        resp_estoque = requests.post(
            f"{PRODUTO_SERVICE_URL}/produtos/{produto_id}/reduzir-estoque",
            json={"quantidade": quantidade},
            timeout=3,
        )
    except requests.ConnectionError:
        return jsonify({"erro": "Serviço de Produtos indisponível"}), 503

    if resp_estoque.status_code == 400:
        return jsonify({"erro": "Estoque insuficiente"}), 400

    # ── Passo 4: registrar pedido localmente ───────────────────
    pedido = {
        "id":         _proximo_id,
        "usuario":    usuario["nome"],
        "produto":    produto["nome"],
        "quantidade": quantidade,
        "total":      produto["preco"] * quantidade,
        "status":     "confirmado",
    }
    _pedidos.append(pedido)
    _proximo_id += 1
    return jsonify(pedido), 201

@app.get("/")
def info():
    return jsonify({
        "servico":  "Pedidos",
        "porta":    5003,
        "depende_de": [
            f"{PRODUTO_SERVICE_URL} (Produtos)",
            f"{USUARIO_SERVICE_URL} (Usuários)",
        ],
    })

if __name__ == "__main__":
    print("\n🛒 Serviço de PEDIDOS rodando em http://localhost:5003\n")
    app.run(port=5003, debug=True)
