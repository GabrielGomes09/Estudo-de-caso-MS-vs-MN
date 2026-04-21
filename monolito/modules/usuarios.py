# ============================================================
# MÓDULO: Usuários
# Responsabilidade: gerenciar usuários
# ============================================================

_usuarios = [
    {"id": 1, "nome": "Alice Silva", "email": "alice@example.com"},
    {"id": 2, "nome": "Bob Santos", "email": "bob@example.com"},
    {"id": 3, "nome": "Carlos Oliveira", "email": "carlos@example.com"},
]

def listar_usuarios():
    return _usuarios

def buscar_usuario(usuario_id: int):
    for u in _usuarios:
        if u["id"] == usuario_id:
            return u
    return None
