# Arquitetura do Sistema (ARCHITECTURE.md) - Agenda Inteligente

Este documento descreve a arquitetura técnica, decisões de design e a organização estrutural da **Agenda Inteligente**. Todas as especificações aqui contidas seguem as diretrizes obrigatórias estabelecidas na [Constituição Técnica](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/TECHNICAL_CONSTITUTION.md).

---

## 1. Visão Geral
A Agenda Inteligente adota uma arquitetura desacoplada baseada em um **Frontend SPA (Single Page Application)** construído em React e um **Backend API RESTful** construído em Python com Django. A plataforma é estruturada para operar de forma multiempresa (multi-tenant) sobre uma base de dados compartilhada (PostgreSQL), garantindo isolamento absoluto de dados no backend, segurança por padrão e auditabilidade contínua.

---

## 2. Diagrama de Alto Nível (Mermaid)

```mermaid
graph TD
    Client["Client (SPA/PWA - React)"]
    API["API Gateway (Nginx / Ingress)"]
    Django["Backend (Django + DRF)"]
    DB[("Database (PostgreSQL)")]
    Redis["Cache & Message Broker (Redis)"]
    Celery["Worker (Celery)"]
    ExtService["External Messaging / Payments Gateways"]

    Client -->|HTTPS / REST| API
    API --> Django
    Django --> DB
    Django --> Redis
    Django --> ExtService
    Celery --> Redis
    Celery --> DB
    Celery --> ExtService
    Django -.->|Dispatch Jobs| Redis
```

---

## 3. Componentes
* **Client (React SPA / PWA):** Camada de visualização executada no navegador do usuário. Utiliza cache local e sincronização assíncrona para garantir alta responsividade.
* **API Gateway / Nginx:** Ponto de entrada que gerencia a terminação SSL, roteamento de tráfego e políticas de rate limiting.
* **Web Server (Django + DRF):** Aplicação backend stateless em camadas, responsável por validar contratos, autenticar sessões, aplicar regras de negócio e persistir dados.
* **Task Queue (Celery + Redis):** Processador de tarefas em segundo plano responsável pelo envio de lembretes, webhooks e geração de relatórios demorados.
* **Database (PostgreSQL):** Repositório de dados relacional que implementa constraints físicas e índices compostos focados em multiempresa.

---

## 4. Módulos do Backend (Django App Structure)
O backend adota uma arquitetura em camadas dividida em aplicativos Django coesos:
* **`core`:** Infraestrutura global, middlewares, filtros de exceção e utilitários de sistema.
* **`companies`:** Gestão de empresas (tenants), unidades e configurações resolvidas.
* **`users`:** Controle de acesso, autenticação JWT, usuários e perfis de permissão.
* **`customers`:** Cadastro centralizado de clientes e históricos.
* **`services`:** Catálogo de serviços oferecidos e regras de associação.
* **`schedules`:** Motores de cálculo de disponibilidade, agendas de profissionais e bloqueios.
* **`appointments`:** Agendamentos (internos e públicos) e controle transacional de status.
* **`notifications`:** Fila de mensagens, lembretes ativos e integrações de WhatsApp.
* **`audit`:** Armazenamento imutável de logs de acesso clínico, financeiro e configurações.

---

## 5. Módulos do Frontend
Organizado sob o diretório `frontend/src/` com base em responsabilidades claras:
* **`assets/`:** Estilos globais (Tailwind CSS) e imagens.
* **`components/`:** Componentes de interface reutilizáveis (botões, modais, formulários).
* **`features/`:** Funcionalidades de negócio autocontidas (ex: `features/appointments/` contendo componentes, hooks e serviços de agendamentos).
* **`hooks/`:** Hooks customizados e lógicas de sincronização com o TanStack Query.
* **`routes/`:** Roteamento declarativo com controle de permissões.
* **`services/`:** Clientes de API estruturados e mapeamento de DTOs.
* **`types/`:** Definições estritas de tipos TypeScript.

---

## 6. Fluxo de uma Requisição

```mermaid
sequenceDiagram
    participant Client as Frontend (React)
    participant Auth as Auth Middleware
    participant Tenant as Tenant Middleware
    participant Controller as DRF View/Controller
    participant UseCase as Domain/Business Logic
    participant Repo as DB Layer (PostgreSQL)

    Client->>Auth: Request (headers: Authorization JWT)
    critical Authenticate
        Auth->>Auth: Validate JWT Signature & Expiration
    end
    Note over Auth: Inject authenticated User in Request

    Auth->>Tenant: Forward Request
    critical Resolve Tenant
        Tenant->>Tenant: Resolve Active Company from User Attachment
    end
    Note over Tenant: Inject authenticated company_id in Request

    Tenant->>Controller: Forward Request
    Controller->>Controller: Validate Input Schemas (DRF Serializers / Zod)
    Controller->>UseCase: Call Case/Domain service (User, company_id, data)
    
    UseCase->>Repo: Query/Mutation (scoped by company_id)
    Repo-->>UseCase: DB Result
    
    UseCase-->>Controller: Return Domain Object / Data
    Controller-->>Client: HTTP Response (JSON DTO)
```

---

## 7. Autenticação
* **Mecanismo:** JSON Web Tokens (JWT) trafegados de forma segura.
* **Configuração:** O token de acesso (`access_token`) possui curta duração. A renovação ocorre via token de atualização (`refresh_token`).
* **Segurança:** O backend valida a assinatura do token e extrai o ID do usuário diretamente, sem expor credenciais em sessões locais de servidor.

---

## 8. Resolução da Empresa Ativa (Tenant Resolution)
* O `company_id` ativo da requisição é obtido exclusivamente a partir do usuário autenticado.
* No banco de dados, o vínculo ocorre via tabela `user_company_attachments` que associa o usuário à empresa e ao seu perfil.
* Em rotas de agendamento público (onde não há usuário autenticado), o `company_id` é resolvido a partir do `slug` da empresa enviado no parâmetro da rota pública, sendo rigorosamente limitado a consultas públicas de disponibilidade.

---

## 9. Resolução das Configurações (ConfigurationResolver)
Para evitar condicionais rígidas (como `if segment == 'barbershop'`), a configuração ativa de uma empresa é gerada no backend e enviada de forma estruturada ao frontend.
* O resolvedor lê e combina em cascata:
  1. Configurações Globais padrão do SaaS.
  2. Parâmetros e labels padrão do Segmento da empresa (ex: "Psicologia" define as labels de "Cliente" para "Paciente" e ativa o módulo de prontuário).
  3. Limitações de Features baseadas no Plano contratado.
  4. Módulos Adicionais ativados por add-on (ex: WhatsApp habilitado).
  5. Personalizações específicas feitas pelo Administrador da Empresa.
* O frontend consome apenas a configuração resolvida para desenhar formulários e labels.

---

## 10. Autorização
* **RBAC Granular (Role-Based Access Control):** Perfis de usuário (ex: Administrador, Recepcionista, Profissional) mapeiam para capacidades explícitas.
* **Validação no Backend:** Todas as rotas do Django REST Framework aplicam middlewares de permissões (`DjangoModelPermissions` customizados) baseados em capacidades específicas (ex: `appointments.cancel`).
* **Autorização Contextual:** Operações críticas validam se o usuário possui acesso ao recurso específico (ex: profissionais só podem visualizar seus próprios prontuários atribuídos).

---

## 11. Integrações Externas (Messaging e Payments)
Seguindo o princípio de separação de infraestrutura, todas as integrações com gateways externos utilizam o padrão de portas e adaptadores.
* **WhatsApp:** Acessado através da interface abstrata `MessagingGateway`, com adaptadores para diferentes provedores homologados.
* **Pagamentos:** Acessado pela interface `PaymentGateway`, desacoplando o fluxo financeiro de fornecedores externos.

---

## 12. Filas e Jobs (Celery + Redis)
Tarefas assíncronas que exigem processamento pesado ou comunicação externa são encaminhadas para filas no Redis e processadas por workers do Celery.
* **Filas Principais:**
  * `notifications`: Envio de mensagens em tempo real e lembretes por WhatsApp.
  * `system`: Geração de relatórios operacionais pesados e rotinas de manutenção.
* **Resiliência:** Implementação de limite de retentativas automáticas e tratamento de falhas com logs de erro estruturados.

---

## 13. Armazenamento de Arquivos
* **Arquivos Públicos (ex: Logos de empresas):** Armazenados em buckets de nuvem pública (S3 compatible) com CDN configurada.
* **Arquivos Privados (ex: Anexos clínicos):** Armazenados com permissão de acesso estrita. O backend gera URLs assinadas temporárias com tempo de expiração curto para visualização de usuários autorizados.

---

## 14. Cache
* **Tecnologia:** Redis compartilhado.
* **Estratégia:** Caching de consultas lentas de disponibilidade e dados de configuração resolvida.
* **Segurança:** Toda chave de cache de escopo empresarial deve conter o prefixo do `company_id` correspondente para mitigar vazamentos horizontais de dados entre inquilinos.

---

## 15. Auditoria (Audit Logs)
* **Objetivo:** Registro imutável de eventos sensíveis.
* **Eventos Auditados:** Alteração de perfis/permissões, alteração de configurações de cobrança, acessos/visualizações de prontuários clínicos, cancelamentos e estornos financeiros.
* **Persistência:** Tabela dedicada no PostgreSQL com restrição de exclusão e edição pela aplicação convencional.

---

## 16. Observabilidade
* **Logs Estruturados:** Formato JSON contendo carimbo de data/hora (UTC), nível (INFO, WARN, ERROR), Correlation ID e contexto operacional.
* **Rastreabilidade:** Middleware injeta um Correlation ID em todas as requisições de entrada, permitindo rastrear o fluxo completo através de chamadas síncronas e assíncronas (Celery).
* **Segurança:** Logs técnicos passam por filtros automáticos que mascaram dados sensíveis (senhas, documentos pessoais e prontuários).

---

## 17. Tratamento de Erros
* **Padronização:** A API responde erros no formato padronizado RFC 7807 (Problem Details).
* **Segurança:** Mensagens de erro destinadas ao cliente final são limpas e explicativas. Stack traces técnicos são suprimidos na produção e registrados exclusivamente no serviço interno de observabilidade.

---

## 18. Estratégia de Testes
* **Pirâmide de Testes:**
  * Testes Unitários de regras de negócio isoladas.
  * Testes de Integração de rotas, middlewares de isolamento multiempresa e autorização.
  * Testes de Interface de componentes React (Jest/Testing Library).
* **Testes de Segurança Obrigatórios:** Testes que validam que requisições sem `company_id` correspondente no token de autenticação recebem erro 403.

---

## 19. Estratégia de Deploy
* **Ambientes:** Isolamento entre Desenvolvimento (local), Homologação (Staging) e Produção (Cloud).
* **Containerização:** Uso de Docker e Docker Compose para garantir consistência de ambiente em todas as fases.
* **Migrações:** Execução automática das migrações do Django durante o pipeline de deploy, com verificação de integridade antes da virada do servidor de aplicação.

---

## 20. Decisões Pendentes
* *Pendente de decisão:* Definição do provedor cloud e estratégia de hosting (AWS, GCP ou VPS dedicada).
* *Pendente de decisão:* Seleção do gateway de pagamento específico homologado (ex: Asaas, Stripe, Mercado Pago) e provedor de WhatsApp (ex: Z-API, Twilio, Evolution).
