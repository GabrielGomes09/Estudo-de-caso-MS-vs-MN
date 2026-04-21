"""
╔══════════════════════════════════════════════════════════════╗
║             MONÓLITO MODULAR — Mini E-Commerce               ║
║                                                              ║
║  Uma única aplicação Flask. Todos os módulos (produtos,      ║
║  usuários, pedidos) rodam no MESMO processo, na MESMA porta. ║
║                                                              ║
║  Comunicação entre módulos: imports Python diretos.          ║
║  Deploy: python app.py  →  http://localhost:5000             ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, jsonify, request
from modules import produtos, usuarios, pedidos

app = Flask(__name__)

# ── Rotas de Produtos ─────────────────────────────────────────
@app.get("/produtos")
def get_produtos():
    return jsonify(produtos.listar_produtos())

@app.get("/produtos/<int:produto_id>")
def get_produto(produto_id):
    produto = produtos.buscar_produto(produto_id)
    if not produto:
        return jsonify({"erro": "Produto não encontrado"}), 404
    return jsonify(produto)

# ── Rotas de Usuários ─────────────────────────────────────────
@app.get("/usuarios")
def get_usuarios():
    return jsonify(usuarios.listar_usuarios())

@app.get("/usuarios/<int:usuario_id>")
def get_usuario(usuario_id):
    usuario = usuarios.buscar_usuario(usuario_id)
    if not usuario:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    return jsonify(usuario)

# ── Rotas de Pedidos ──────────────────────────────────────────
@app.get("/pedidos")
def get_pedidos():
    return jsonify(pedidos.listar_pedidos())

@app.post("/pedidos")
def post_pedido():
    dados = request.get_json()
    resultado, status = pedidos.criar_pedido(
        usuario_id=dados.get("usuario_id"),
        produto_id=dados.get("produto_id"),
        quantidade=dados.get("quantidade", 1),
    )
    return jsonify(resultado), status

# ── Info da arquitetura ───────────────────────────────────────
@app.get("/")
def info():
    return jsonify({
        "arquitetura": "Monólito Modular",
        "porta":       5000,
        "modulos":     ["produtos", "usuarios", "pedidos"],
        "descricao":   "Tudo num único processo. Módulos se comunicam por import Python direto.",
    })

if __name__ == "__main__":
    print("\n🏗️  MONÓLITO MODULAR rodando em http://localhost:5000\n")
    app.run(port=5000, debug=True)
