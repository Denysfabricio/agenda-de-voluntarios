# CCChristus Agenda

**Sistema de gerenciamento de eventos, voluntários e escalas da equipe de mídia da igreja.**

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-banco%20de%20dados-003B57?logo=sqlite&logoColor=white)

O CCChristus Agenda é um projeto desenvolvido com o objetivo de facilitar a organização da equipe de mídia da igreja, centralizando o gerenciamento de voluntários, eventos e escalas de serviço em uma única plataforma.

Mais do que um projeto de programação, esta aplicação surgiu de uma necessidade real da nossa igreja: tornar a organização da equipe mais prática, eficiente e acessível.

## Sobre o projeto

A ideia surgiu a partir da necessidade de melhorar a comunicação e a organização dos membros que participam da equipe de mídia, facilitando o acompanhamento das escalas e dos compromissos.

O desenvolvimento está sendo realizado com Python e FastAPI no back-end, utilizando SQLite para armazenamento dos dados, além de HTML e CSS na construção da interface.

O projeto também conta com a colaboração de um amigo que faz parte da mesma equipe de mídia, contribuindo especialmente com a estrutura visual e o front-end da aplicação.

## Funcionalidades

### Implementadas
- Cadastro de voluntários.
- Listagem de voluntários.
- Atualização dos dados dos voluntários.
- Desativação de voluntários sem excluir seus registros do banco de dados.
- Validação de dados com Pydantic.
- Persistência de dados utilizando SQLite.
- Interface inicial integrada ao FastAPI.

### Em desenvolvimento
- Gerenciamento de eventos e cultos.
- Criação e gerenciamento de escalas.
- Associação de voluntários às funções de cada evento.
- Sistema de confirmação de participação.
- Acompanhamento das confirmações pela liderança.
- Envio de lembretes automáticos pelo WhatsApp.

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do back-end |
| FastAPI | Construção da API |
| SQLite | Banco de dados |
| Pydantic | Validação de dados |
| HTML5 | Estrutura da interface |
| CSS3 | Estilização da interface |
| JavaScript | Integração e interatividade (em desenvolvimento) |
| Git e GitHub | Versionamento e armazenamento do código |

## Endpoints da API

Atualmente, a API conta com as rotas da página inicial e do gerenciamento de voluntários (CRUD com desativação lógica). As tabelas `voluntarios`, `eventos` e `escalas` já são criadas automaticamente na inicialização da aplicação.

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/` | Retorna a página inicial (`templates/index.html`) |
| `POST` | `/voluntarios` | Cadastra um novo voluntário (`201 Created`) |
| `GET` | `/voluntarios` | Lista todos os voluntários cadastrados |
| `PUT` | `/voluntarios/{voluntario_id}` | Atualiza os dados de um voluntário (`404` se não encontrado) |
| `DELETE` | `/voluntarios/{voluntario_id}` | Desativa um voluntário sem excluí-lo do banco (`ativo = 0`; `404` se não encontrado ou já desativado) |

**Corpo esperado em `POST /voluntarios` e `PUT /voluntarios/{voluntario_id}`:**

```json
{
  "nome": "Nome do voluntário",
  "telefone": "11999999999"
}
```

- `nome`: mínimo de 2 caracteres.
- `telefone`: mínimo de 8 caracteres.

> A documentação interativa completa está disponível em `http://127.0.0.1:8000/docs` com o servidor em execução.

## Estrutura do projeto

```text
agenda-de-voluntarios/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── database.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/
│
├── templates/
│   └── index.html
│
├── .venv/               # Ambiente virtual (criado localmente, ignorado pelo Git)
├── agenda.db            # Banco SQLite (gerado ao iniciar, ignorado pelo Git)
├── .gitignore
├── README.md
└── requirements.txt
```

## Como executar o projeto

### Pré-requisitos

- Python 3
- Git

### Passo a passo

**1. Clone o repositório**

```bash
git clone https://github.com/Denysfabricio/agenda-de-voluntarios.git
```

**2. Entre na pasta do projeto**

```bash
cd agenda-de-voluntarios
```

**3. Crie um ambiente virtual**

```bash
python -m venv .venv
```

**4. Ative o ambiente virtual**

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**5. Instale as dependências**

```bash
pip install -r requirements.txt
```

**6. Execute a aplicação**

```bash
uvicorn app.main:app --reload
```

**7. Acesse no navegador**

- Aplicação: http://127.0.0.1:8000/
- Documentação da API: http://127.0.0.1:8000/docs

## Próximos objetivos

- Concluir as operações de gerenciamento de eventos.
- Implementar o gerenciamento completo das escalas.
- Integrar a interface ao banco de dados por meio da API.
- Desenvolver o sistema de confirmações.
- Implementar a integração oficial com a plataforma WhatsApp Business.
- Melhorar a segurança e a experiência de utilização.

## Colaboração

Este projeto está sendo desenvolvido por um integrante da equipe de mídia da igreja, com a colaboração de um amigo que também faz parte da equipe e contribuiu com o desenvolvimento da interface visual.

A iniciativa busca unir aprendizado, tecnologia e serviço, criando uma ferramenta que possa ajudar na organização e no funcionamento da equipe.

---

**CCChristus Agenda — Tecnologia a serviço da organização e da comunidade.**