<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=200&color=gradient&customColorList=0:1F9BD4,50:2E75B6,100:16265F&text=Async%20Bank%20API&fontColor=ffffff&fontSize=50&fontAlignY=38&desc=API%20REST%20de%20alta%20performance%20para%20transferências%20bancárias&descAlignY=58&descSize=17" width="100%"/>

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://sqlalchemy.org)
[![JWT](https://img.shields.io/badge/JWT-Auth-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)](.)

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](.)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=flat-square&logo=fastapi&logoColor=white)](.)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%20Async-D71F00?style=flat-square)](.)
[![Alembic](https://img.shields.io/badge/Alembic-Migrations-6B8E23?style=flat-square)](.)
[![Pytest](https://img.shields.io/badge/Pytest-AsyncIO-0A9EDC?style=flat-square&logo=pytest&logoColor=white)](.)

</div>

---

## 🏦 Sobre o Projeto

**Async Bank API** é uma API REST de alta performance para transferências bancárias, construída com as melhores práticas de desenvolvimento moderno em Python. O projeto implementa operações financeiras críticas com **transações atômicas**, garantindo integridade total dos dados mesmo sob carga concorrente.

> **Destaque arquitetural:** Todas as operações de I/O são assíncronas (async/await), permitindo alta concorrência sem bloqueio de threads — fundamental para sistemas bancários que precisam processar centenas de transferências simultâneas.

---

## 🚀 Funcionalidades

- **🔐 Autenticação JWT** — Registro e login com tokens Bearer seguros
- **🔒 Hash de senhas** — Bcrypt com salt automático
- **💸 Transferências atômicas** — Débito + crédito em uma única transação SQL
- **⚡ I/O 100% assíncrono** — FastAPI + SQLAlchemy 2.0 Async + aiosqlite
- **🧪 Testes completos** — Pytest com AsyncIO e cliente HTTP assíncrono
- **📦 Migrações** — Alembic para versionamento do schema do banco
- **📋 Documentação automática** — Swagger UI e ReDoc gerados pelo FastAPI

---

## 🛠️ Stack Tecnológica

<div align="center">

[![My Skills](https://skillicons.dev/icons?i=python,fastapi,sqlite&theme=dark)](https://skillicons.dev)

</div>

| Camada | Tecnologia | Versão | Função |
|---|---|---|---|
| **Framework** | FastAPI | 0.110+ | Roteamento, validação, documentação |
| **ORM** | SQLAlchemy | 2.0 Async | Acesso ao banco com async |
| **Driver DB** | aiosqlite | 0.19+ | SQLite assíncrono |
| **Migrations** | Alembic | 1.13+ | Versionamento do schema |
| **Auth** | python-jose | 3.3+ | Geração/validação de JWT |
| **Hash** | passlib[bcrypt] | 1.7+ | Hash seguro de senhas |
| **Testes** | pytest-asyncio | 0.23+ | Testes assíncronos |
| **Validação** | Pydantic | 2.x | Schemas de entrada/saída |

---

## 📁 Estrutura do Projeto

```
api_bank/
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── auth.py          ← POST /auth/signup, POST /auth/login
│   │   │   └── transactions.py  ← POST /transactions/transfer
│   │   └── dependencies.py      ← Injeção de dependências (DB session, user)
│   ├── core/
│   │   ├── config.py            ← Configurações (SECRET_KEY, algoritmo JWT)
│   │   ├── security.py          ← Hash/verify de senha, criação de tokens
│   │   └── exceptions.py        ← Handlers de erros HTTP customizados
│   └── db/
│       ├── base.py              ← DeclarativeBase do SQLAlchemy
│       ├── models.py            ← Modelos User e Transaction
│       ├── schemas.py           ← Schemas Pydantic (request/response)
│       └── session.py           ← AsyncEngine e AsyncSession factory
├── alembic/
│   ├── env.py
│   └── versions/
│       └── 001_initial.py       ← Migração inicial
├── tests/
│   ├── conftest.py              ← Fixtures assíncronas (app, DB, client)
│   ├── test_auth.py             ← Testes de autenticação
│   └── test_transactions.py     ← Testes de transferência
├── alembic.ini
├── requirements.txt
└── README.md
```

---

## 📡 Endpoints da API

<details>
<summary><strong>🔐 POST /auth/signup — Cadastro de usuário</strong></summary>

**Request Body:**
```json
{
  "username": "joao_silva",
  "email": "joao@email.com",
  "password": "SenhaSegura@123",
  "saldo_inicial": 1000.00
}
```

**Response 201:**
```json
{
  "id": 1,
  "username": "joao_silva",
  "email": "joao@email.com",
  "saldo": 1000.00,
  "created_at": "2024-05-15T10:30:00Z"
}
```

</details>

<details>
<summary><strong>🔑 POST /auth/login — Autenticação</strong></summary>

**Request Body:**
```json
{
  "username": "joao_silva",
  "password": "SenhaSegura@123"
}
```

**Response 200:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

</details>

<details>
<summary><strong>💸 POST /transactions/transfer — Transferência (requer JWT)</strong></summary>

**Header:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "destinatario_id": 2,
  "valor": 250.00,
  "descricao": "Pagamento aluguel"
}
```

**Response 200:**
```json
{
  "transaction_id": "txn_a1b2c3d4",
  "status": "concluida",
  "remetente": "joao_silva",
  "destinatario": "maria_santos",
  "valor": 250.00,
  "saldo_apos": 750.00,
  "timestamp": "2024-05-15T10:35:22Z"
}
```

**Erros possíveis:**
| Código | Motivo |
|---|---|
| `400` | Saldo insuficiente |
| `401` | Token ausente ou expirado |
| `404` | Destinatário não encontrado |
| `422` | Dados de entrada inválidos |

</details>

---

## 💡 Implementação — Transação Atômica

```python
# src/api/routes/transactions.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

async def realizar_transferencia(
    remetente_id: int,
    destinatario_id: int,
    valor: float,
    db: AsyncSession
) -> dict:
    """
    Transferência atômica: débito e crédito em uma única transação.
    Em caso de falha, ROLLBACK automático garante consistência.
    """
    async with db.begin():
        # Lock otimista: busca ambos os usuários com SELECT FOR UPDATE
        remetente = await db.get(User, remetente_id, with_for_update=True)
        destinatario = await db.get(User, destinatario_id, with_for_update=True)

        if not remetente or not destinatario:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")

        if remetente.saldo < valor:
            raise HTTPException(status_code=400, detail="Saldo insuficiente")

        # Operação atômica — débito + crédito
        remetente.saldo   -= valor
        destinatario.saldo += valor

        transacao = Transaction(
            remetente_id   = remetente_id,
            destinatario_id= destinatario_id,
            valor          = valor,
            status         = "concluida"
        )
        db.add(transacao)
        # commit automático ao sair do bloco `async with db.begin()`

    return {"transaction_id": str(transacao.id), "saldo_apos": remetente.saldo}
```

---

## 🧪 Testes

```python
# tests/test_transactions.py
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_transferencia_sucesso(async_client: AsyncClient, tokens):
    """Transferência válida deve retornar 200 e saldos atualizados."""
    response = await async_client.post(
        "/transactions/transfer",
        json={"destinatario_id": 2, "valor": 100.0},
        headers={"Authorization": f"Bearer {tokens['user1']}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "concluida"
    assert data["saldo_apos"] == 900.0  # saldo inicial 1000 - 100

@pytest.mark.asyncio
async def test_saldo_insuficiente(async_client: AsyncClient, tokens):
    """Transferência acima do saldo deve retornar 400."""
    response = await async_client.post(
        "/transactions/transfer",
        json={"destinatario_id": 2, "valor": 99999.0},
        headers={"Authorization": f"Bearer {tokens['user1']}"}
    )
    assert response.status_code == 400
    assert "insuficiente" in response.json()["detail"].lower()
```

```bash
# Executar todos os testes
pytest tests/ -v --asyncio-mode=auto

# Com cobertura de código
pytest tests/ --cov=src --cov-report=html
```

---

## ⚡ Como Rodar

```bash
# 1. Clonar o repositório
git clone https://github.com/fassir/api_bank.git
cd api_bank

# 2. Criar e ativar ambiente virtual
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Rodar migrações
alembic upgrade head

# 5. Iniciar o servidor
uvicorn src.main:app --reload --port 8000

# Documentação disponível em:
# http://localhost:8000/docs      ← Swagger UI
# http://localhost:8000/redoc     ← ReDoc
```

---

## 👤 Autor

<div align="center">

| | |
|---|---|
| **Nome** | Fabio Piassi |
| **LinkedIn** | [linkedin.com/in/fabio-piassi](https://linkedin.com/in/fabio-piassi) |
| **GitHub** | [github.com/fassir](https://github.com/fassir) |

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=120&color=gradient&customColorList=0:16265F,50:2E75B6,100:1F9BD4&section=footer" width="100%"/>

*Desenvolvido por [Fabio Piassi](https://github.com/fassir) • Async Bank API — FastAPI + SQLAlchemy 2.0*

</div>
