# Agenda Inteligente - Plataforma SaaS de Agendamento Multiempresa

A **Agenda Inteligente** é uma plataforma SaaS multiempresa, modular, altamente configurável por segmento e responsiva, projetada para gerenciar agendamentos, profissionais, clientes e pagamentos.

Este repositório está estruturado em um monorepo para facilitar o desenvolvimento integrado e desacoplado entre o frontend e o backend, em total conformidade com a [Constituição Técnica](docs/TECHNICAL_CONSTITUTION.md) do projeto.

---

## 📂 Estrutura do Repositório

Abaixo está o mapeamento de pastas do repositório:

```text
agenda-inteligente/
├── .github/                # Configurações do GitHub (workflows de CI/CD)
│   └── workflows/
├── backend/                # Código-fonte da API Backend (Python + Django + DRF)
├── frontend/               # Código-fonte da SPA Frontend (React + Vite + TS)
├── docs/                   # Documentação técnica e especificações arquiteturais
│   ├── ADR/                # Architectural Decision Records (Decisões de Design)
│   ├── TECHNICAL_CONSTITUTION.md # Regras obrigatórias de desenvolvimento
│   ├── PRODUCT_REQUIREMENTS.md   # Visão, personas e escopo do MVP
│   ├── ARCHITECTURE.md           # Desenho técnico e fluxos de dados
│   ├── DATABASE_MODEL.md         # Modelo físico/conceitual de dados
│   └── IMPLEMENTATION_PLAN.md    # Plano de implementação em fases pequenas
├── infrastructure/         # Configurações de infraestrutura (Terraform, Ingress, etc.)
├── scripts/                # Scripts de apoio e automações locais (seeds, backups)
├── .editorconfig           # Padrão de formatação de código para IDEs
├── .gitignore              # Lista de arquivos ignorados no controle de versão
├── .env.example            # Variáveis de ambiente de exemplo (sem dados reais)
├── docker-compose.yml      # Orquestração local do banco de dados (Postgres) e cache (Redis)
└── README.md               # Este arquivo de documentação geral
```

---

## 🛠️ Tecnologias Principais Aprovadas

* **Backend:** Python, Django, Django REST Framework, PostgreSQL, Celery, Redis.
* **Frontend:** React, TypeScript (modo estrito), Vite, Tailwind CSS, TanStack Query.
* **Mensageria/Notificações:** Abstrações de WhatsApp via Portas e Adaptadores.
* **Ambiente Local:** Docker & Docker Compose.

---

## 🚦 Primeiros Passos (Setup de Infraestrutura)

Atualmente, o repositório encontra-se em fase de preparação estrutural. Para iniciar os serviços locais de banco de dados e cache (PostgreSQL e Redis):

1. **Configurar Variáveis de Ambiente:**
   Copie o arquivo `.env.example` para `.env` na raiz do projeto:
   ```bash
   cp .env.example .env
   ```
   *Nota: Ajuste as senhas locais no arquivo `.env` recém-criado.*

2. **Subir os Containers Básicos:**
   Execute o Docker Compose para iniciar o banco de dados e o cache Redis:
   ```bash
   docker compose up -d
   ```

3. **Verificar os Serviços:**
   Garanta que as portas 5432 (Postgres) e 6379 (Redis) estejam disponíveis localmente.

---

## ⚖️ Diretrizes Obrigatórias de Desenvolvimento

Toda contribuição ou início de tarefa de desenvolvimento deve respeitar rigorosamente a [Constituição Técnica](docs/TECHNICAL_CONSTITUTION.md). É proibido:
1. Ignorar ou contornar a validação de `company_id` em operações de banco de dados.
2. Iniciar uma nova fase de implementação sem antes concluir todos os testes da fase atual.
3. Versionar arquivos secretos ou o arquivo `.env` local.
4. Acoplar lógicas de negócios específicas de segmentos em controllers ou componentes frontend.
