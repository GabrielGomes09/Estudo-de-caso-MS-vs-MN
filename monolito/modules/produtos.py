# ============================================================
# MÓDULO: Produtos
# Responsabilidade: gerenciar produtos e estoque
# ============================================================

_produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3000.00, "estoque": 10},
    {"id": 2, "nome": "Mouse", "preco": 50.00, "estoque": 100},
    {"id": 3, "nome": "Teclado", "preco": 150.00, "estoque": 50},
]

def listar_produtos():
    return _produtos

def buscar_produto(produto_id: int):
    for p in _produtos:
        if p["id"] == produto_id:
            return p
    return None

def reduzir_estoque(produto_id: int, quantidade: int) -> bool:
    """Reduz o estoque. Retorna True se bem-sucedido, False se insuficiente."""
    produto = buscar_produto(produto_id)
    if not produto or produto["estoque"] < quantidade:
        return False
    
    produto["estoque"] -= quantidade
    return True
