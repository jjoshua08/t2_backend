# Projeto de API REST - Gerenciamento de Dados (Departamento Pessoal)

## Descrição do Projeto
Esta é uma API RESTful completa desenvolvida em Python com o framework **FastAPI**. O sistema foi construído para gerenciar o cadastro de Funcionários de uma empresa, provendo todas as operações de CRUD (Create, Read, Update, Delete). 

A aplicação utiliza o **PostgreSQL** como banco de dados relacional e está 100% conteinerizada utilizando **Docker** e **Docker Compose**, o que garante padronização e facilidade de execução em qualquer ambiente. Além disso, o projeto conta com uma suíte de testes automatizados via **Pytest** para validar as lógicas de negócio e as respostas HTTP.

### Tecnologias Utilizadas:
* Python 3.11
* FastAPI
* PostgreSQL (banco de dados)
* SQLAlchemy (ORM)
* Docker & Docker Compose
* Pytest & HTTPX (Testes)

---

## Instruções para Execução da Aplicação

### Pré-requisitos
* Ter o [Docker](https://docs.docker.com/get-docker/) instalado na sua máquina.
* Ter o [Docker Compose](https://docs.docker.com/compose/install/) instalado.

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone <https://github.com/jjoshua08/t2_backend.git>
   cd t2_backend