# Projeto de API REST — Gerenciamento de Dados (Departamento Pessoal)

## Descrição do Projeto

Esta é uma API RESTful completa desenvolvida em Python com o framework **FastAPI**. O sistema foi construído para gerenciar o cadastro de funcionários de uma empresa, provendo todas as operações de CRUD (Create, Read, Update, Delete).

A aplicação utiliza o **PostgreSQL** como banco de dados relacional e está 100% conteinerizada com **Docker** e **Docker Compose**, garantindo padronização e facilidade de execução em qualquer ambiente. O projeto também conta com uma suíte de testes automatizados via **Pytest** para validar as lógicas de negócio e as respostas HTTP.

### Tecnologias Utilizadas

| Tecnologia | Função |
|---|---|
| Python 3.11 | Linguagem principal |
| FastAPI | Framework web |
| PostgreSQL | Banco de dados relacional |
| SQLAlchemy | ORM |
| Docker & Docker Compose | Conteinerização |
| Pytest & HTTPX | Testes automatizados |

---

## Instruções para Execução

### Pré-requisitos

- [Docker](https://docs.docker.com/get-docker/) instalado
- [Docker Compose](https://docs.docker.com/compose/install/) instalado

### Passo a Passo

**1. Clone o repositório:**

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd meu-projeto-api
```

**2. Suba os contêineres:**

Na raiz do projeto, execute:

```bash
docker-compose up -d --build
```

> **Nota:** A flag `-d` executa em background e `--build` garante que a imagem da API seja reconstruída.

**3. Acesse a API:**

Com os contêineres rodando, a API estará disponível na porta `8000`:

- Swagger UI (interativa): [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

**4. Para parar os contêineres:**

```bash
docker-compose down
```