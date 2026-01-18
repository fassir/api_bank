# 🏦 API de Transferência Bancária Assíncrona (Async Bank API)

![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0+-005571?style=flat&logo=fastapi)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)

Uma API REST de alta performance para transferências bancárias, construída para demonstrar as melhores práticas modernas em Python. Possui **FastAPI**, **SQLAlchemy (Async)**, **Alembic**, **Autenticação JWT** e **Transações Atômicas**.

---

## 🚀 Funcionalidades

- **⚡ Núcleo Assíncrono**: Construído sobre `asyncio`.
- **🔒 Segurança**: Autenticação JWT e hash de senhas (Bcrypt).
- **💾 Banco de Dados**: SQLite (Async) via `aiosqlite`.
- **✅ Confiabilidade**: Transações atômicas garantem integridade nas transferências.

---

## 🛠️ Tech Stack
- **Framework**: FastAPI
- **ORM**: SQLAlchemy 2.0 (Async)
- **Validação**: Pydantic v2
- **Testes**: Pytest + AsyncIO

---

## 🏁 Como Começar

1.  **Instalação**:
    ```bash
    git clone https://github.com/seuusuario/async-bank-api.git
    cd async-bank-api
    python -m venv venv
    .\venv\Scripts\activate  # Windows
    pip install -r requirements.txt
    ```

2.  **Banco de Dados**:
    ```bash
    alembic upgrade head
    ```

3.  **Execução**:
    ```bash
    uvicorn src.main:app --reload
    ```
    Acesse a documentação em: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📚 Documentação das Chamadas da API

Abaixo estão exemplos detalhados de como interagir com os principais endpoints.

### 1. Autenticação

#### Cadastro de Usuário (Signup)
Cria um novo usuário e uma conta bancária associada.

- **URL**: `POST /api/v1/auth/signup`
- **Corpo (JSON)**:
    ```json
    {
      "email": "usuario@exemplo.com",
      "password": "senha123",
      "full_name": "Fulano de Tal"
    }
    ```

#### Login
Retorna o token de acesso (JWT) necessário para fazer transações.

- **URL**: `POST /api/v1/auth/login`
- **Form-Data**:
    - `username`: usuario@exemplo.com
    - `password`: senha123
- **Resposta**:
    ```json
    {
      "access_token": "eyJhbGciOiJIUzI1NiIs...",
      "token_type": "bearer"
    }
    ```

---

### 2. Transações

⚠️ **Atenção**: Todas as chamadas abaixo exigem o header `Authorization`.
- **Header**: `Authorization: Bearer <seu_access_token>`

#### Depósito
Adiciona dinheiro à sua própria conta.

- **URL**: `POST /api/v1/transactions/deposit`
- **Corpo (JSON)**:
    ```json
    {
      "amount": 100.00,
      "type": "deposit"
    }
    ```

#### Saque
Retira dinheiro da sua conta (verifica se há saldo).

- **URL**: `POST /api/v1/transactions/withdraw`
- **Corpo (JSON)**:
    ```json
    {
      "amount": 50.00,
      "type": "withdraw"
    }
    ```

#### Transferência
Transfere dinheiro para outra conta de forma atômica (tudo ou nada).

- **URL**: `POST /api/v1/transactions/transfer`
- **Corpo (JSON)**:
    ```json
    {
      "amount": 20.00,
      "type": "transfer",
      "to_account_number": "00000002" 
    }
    ```
    *Nota: `to_account_number` é o número da conta de destino.*

#### Histórico de Transações
Visualiza todas as transações enviadas e recebidas.

- **URL**: `GET /api/v1/transactions/history`
- **Parâmetros Opcionais**: `skip=0`, `limit=100`

---

## 🧪 Executando Testes

Para garantir que tudo está funcionando:

```bash
pytest
```

## 🛡️ Licença

Este projeto está licenciado sob a Licença MIT.
