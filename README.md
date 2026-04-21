# Mini E-Commerce — Estudo de Caso

## Microsserviços vs Monólito Modular

---

## 📁 Estrutura do Projeto

```
monolito/
│   app.py
└── modules/
    ├── produtos.py
    ├── usuarios.py
    └── pedidos.py

microsservicos/
├── produto_service/app.py
├── usuario_service/app.py
└── pedido_service/app.py

demo.py
```

---

## ⚙️ Instalação

```bash
pip install flask requests
```

---

## 🚀 Como rodar

### Opção A — Monólito apenas

Abra **1 terminal**:

```bash
cd monolito
python app.py
```

Acesse: http://localhost:5000

---

### Opção B — Microsserviços

Abra **3 terminais** (um por serviço):

**Terminal 1:**

```bash
cd microsservicos/produto_service
python app.py
```

**Terminal 2:**

```bash
cd microsservicos/usuario_service
python app.py
```

**Terminal 3:**

```bash
cd microsservicos/pedido_service
python app.py
```

---

### Opção C — Rodar demo automatizada (recomendado para apresentação)

Com os servidores no ar, abra **mais um terminal**:

```bash
python demo.py
```
