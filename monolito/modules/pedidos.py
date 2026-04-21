# ============================================================
# MÓDULO: Pedidos
# Responsabilidade: criar e gerenciar pedidos
# Depende dos módulos de Produtos e Usuários — importação direta!
# ============================================================

from modules.produtos import buscar_produto, reduzir_estoque
from modules.usuarios import buscar_usuario

_pedidos = []
_proximo_id = 1

def criar_pedido(usuario_id: int, produto_id: int, quantidade: int):
    global _proximo_id

    # Validações chamando outros módulos diretamente (sem rede)
    usuario = buscar_usuario(usuario_id)
    if not usuario:
        return {"erro": "Usuário não encontrado"}, 404

    produto = buscar_produto(produto_id)
    if not produto:
        return {"erro": "Produto não encontrado"}, 404

    if not reduzir_estoque(produto_id, quantidade):
        return {"erro": "Estoque insuficiente"}, 400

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
    return pedido, 201

def listar_pedidos():
    return _pedidos
