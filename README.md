# Auth Simples

API de autenticação construída com FastAPI, SQLAlchemy, SQLite, Passlib e JWT.

## Requisitos

- Python 3.13 ou superior
- `pip`

## Instalação

No Windows PowerShell, execute na raiz do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requeriments.txt
```

Crie um arquivo `.env` na raiz com as configurações abaixo:

```env
SECRET_KEY=gere-uma-chave-secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./sql_app.db
```

## Execução

Com o ambiente virtual ativado:

```powershell
fastapi dev main.py
```

A API estará disponível em `http://127.0.0.1:8000`.

A documentação interativa pode ser acessada em:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Rotas

### Cadastro

`POST /auth/register`

Exemplo de requisição:

```json
{
  "email": "usuario@example.com",
  "username": "usuario",
  "password": "senha-segura"
}
```

### Login

`POST /auth/login`

Exemplo de requisição:

```json
{
  "email": "usuario@example.com",
  "username": "usuario",
  "password": "senha-segura"
}
```

Em caso de sucesso, a API retorna um token JWT:

```json
{
  "access_token": "token-gerado",
  "token_type": "bearer"
}
```

## Estrutura

```text
.
├── main.py                  # Inicialização da aplicação FastAPI
├── requeriments.txt         # Dependências Python
├── src/
│   ├── controller/          # Rotas HTTP
│   ├── database/            # Configuração do SQLAlchemy e sessões
│   ├── exeptions/           # Exceções HTTP
│   ├── model/               # Modelos das tabelas do banco
│   ├── schemas/             # Validação de entrada e saída
│   ├── security/            # Geração de tokens JWT
│   └── service/             # Regras de negócio da autenticação
└── .env                     # Configurações locais, não versionado
```

## Observações

- As senhas são armazenadas como hash usando bcrypt.
- O banco SQLite é criado localmente e não deve ser versionado.
- Nunca publique o arquivo `.env` nem reutilize sua `SECRET_KEY` em produção.
