"""
╔══════════════════════════════════════════════════════════════╗
║                    SCRIPT DE DEMO                            ║
║     Testa Monólito e Microsserviços e mostra diferenças      ║
║                                                              ║
║  USO: python demo.py                                         ║
║  (rode com os servidores já no ar em outros terminais)       ║
╚══════════════════════════════════════════════════════════════╝
"""

import requests
import json

def titulo(texto):
    print(f"\n{'='*60}")
    print(f"  {texto}")
    print('='*60)

def subtitulo(texto):
    print(f"\n── {texto} ──")

def mostrar(resp):
    print(f"  Status : {resp.status_code}")
    print(f"  Resposta: {json.dumps(resp.json(), ensure_ascii=False, indent=4)}")

BASE_MONO = "http://localhost:5000"
BASE_PROD = "http://localhost:5001"
BASE_USUA = "http://localhost:5002"
BASE_PEDI = "http://localhost:5003"

# ══════════════════════════════════════════════════════════════
titulo("1. MONÓLITO MODULAR — Uma porta, tudo junto")
# ══════════════════════════════════════════════════════════════

subtitulo("Listar produtos")
mostrar(requests.get(f"{BASE_MONO}/produtos"))

subtitulo("Buscar usuário")
mostrar(requests.get(f"{BASE_MONO}/usuarios/1"))

subtitulo("Criar pedido (chama módulos internamente, sem HTTP)")
mostrar(requests.post(f"{BASE_MONO}/pedidos", json={
    "usuario_id": 1,
    "produto_id": 2,
    "quantidade": 1
}))

subtitulo("Ver pedidos criados")
mostrar(requests.get(f"{BASE_MONO}/pedidos"))

# ══════════════════════════════════════════════════════════════
titulo("2. MICROSSERVIÇOS — Três processos, três portas")
# ══════════════════════════════════════════════════════════════

subtitulo("Listar produtos (Serviço Produtos :5001)")
mostrar(requests.get(f"{BASE_PROD}/produtos"))

subtitulo("Buscar usuário (Serviço Usuários :5002)")
mostrar(requests.get(f"{BASE_USUA}/usuarios/1"))

subtitulo("Criar pedido (Serviço Pedidos :5003 → chama :5001 e :5002 via HTTP)")
mostrar(requests.post(f"{BASE_PEDI}/pedidos", json={
    "usuario_id": 1,
    "produto_id": 2,
    "quantidade": 1
}))

subtitulo("Ver pedidos (Serviço Pedidos :5003)")
mostrar(requests.get(f"{BASE_PEDI}/pedidos"))

# ══════════════════════════════════════════════════════════════
titulo("3. DEMONSTRAÇÃO DE FALHA — O que muda em cada arquitetura?")
# ══════════════════════════════════════════════════════════════

print("""
  MONÓLITO:
    → Se a app cair, TUDO para.
    → Se o módulo de produtos tiver um bug, afeta pedidos e usuários.

  MICROSSERVIÇOS:
    → Se o serviço de Usuários cair, só ele para.
    → Veja o que acontece ao criar pedido com serviço de usuário simulado como off:
""")

# Simula chamada ao serviço de pedidos pedindo usuário inexistente
subtitulo("Pedido com usuário inválido (erro isolado no serviço de Pedidos)")
mostrar(requests.post(f"{BASE_PEDI}/pedidos", json={
    "usuario_id": 99,  # não existe
    "produto_id": 1,
    "quantidade": 1
}))

print("\n✅ Demo concluída!\n")

