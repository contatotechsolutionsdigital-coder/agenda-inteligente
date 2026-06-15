# Modelo de Banco de Dados (DATABASE_MODEL.md) - Agenda Inteligente

Este documento apresenta a especificação do modelo de dados conceitual inicial da **Agenda Inteligente**, contendo a modelagem das áreas de plataforma global, empresas, usuários, operação, agenda e auditoria. 

Todas as entidades de escopo empresarial contêm obrigatoriamente a coluna `company_id` para garantir o isolamento multiempresa absoluto exigido pela [Constituição Técnica](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/TECHNICAL_CONSTITUTION.md).

---

## 1. Diagrama ER Conceitual (Mermaid)

```mermaid
erDiagram
    %% PLATAFORMA GLOBAL
    SEGMENT ||--o{ COMPANY : "possui"
    PLAN ||--o{ PLAN-FEATURE : "define"
    FEATURE-DEFINITION ||--o{ PLAN-FEATURE : "associa"
    ADD-ON ||--o{ COMPANY-ADD-ON : "contrata"

    %% EMPRESAS
    COMPANY ||--o{ UNIT : "possui"
    COMPANY ||--o{ COMPANY-SUBSCRIPTION : "possui"
    COMPANY ||--o{ COMPANY-ADD-ON : "contrata"
    COMPANY ||--o{ COMPANY-FEATURE : "possui"
    COMPANY ||--o{ COMPANY-SETTING : "possui"
    COMPANY ||--o{ COMPANY-LABEL : "possui"

    %% USUÁRIOS
    USER ||--o{ COMPANY-MEMBERSHIP : "pertence"
    COMPANY ||--o{ COMPANY-MEMBERSHIP : "possui"
    ROLE ||--o{ COMPANY-MEMBERSHIP : "atribui"
    ROLE ||--o{ ROLE-PERMISSION : "contem"
    PERMISSION ||--o{ ROLE-PERMISSION : "vincula"
    COMPANY ||--o{ COMPANY-INVITATION : "envia"

    %% OPERAÇÃO
    COMPANY ||--o{ CUSTOMER : "cadastra"
    COMPANY ||--o{ PROFESSIONAL : "vincula"
    PROFESSIONAL ||--o{ PROFESSIONAL-UNIT : "atende"
    UNIT ||--o{ PROFESSIONAL-UNIT : "hospeda"
    COMPANY ||--o{ SERVICE : "oferece"
    PROFESSIONAL ||--o{ PROFESSIONAL-SERVICE : "presta"
    SERVICE ||--o{ PROFESSIONAL-SERVICE : "mapeia"
    PROFESSIONAL ||--o{ WORKING-SCHEDULE : "possui"
    PROFESSIONAL ||--o{ SCHEDULE-BREAK : "possui"
    COMPANY ||--o{ SCHEDULE-BLOCK : "bloqueia"
    COMPANY ||--o{ RESOURCE : "gerencia"

    %% AGENDA
    CUSTOMER ||--o{ APPOINTMENT : "agenda"
    PROFESSIONAL ||--o{ APPOINTMENT : "executa"
    SERVICE ||--o{ APPOINTMENT : "solicita"
    UNIT ||--o{ APPOINTMENT : "localiza"
    APPOINTMENT ||--o{ APPOINTMENT-RESOURCE : "aloca"
    RESOURCE ||--o{ APPOINTMENT-RESOURCE : "compromete"
    APPOINTMENT ||--o{ APPOINTMENT-STATUS-HISTORY : "registra"

    %% AUDITORIA
    COMPANY ||--o{ AUDIT-LOG : "registra"
```

---

## 2. Área: Plataforma Global

### Segment
* **Responsabilidade:** Representa os segmentos de atuação suportados (ex: Barbearia, Psicologia, Nutrição) e serve como preset de metadados.
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `name` (string), `slug` (string, único), `config_preset` (JSON - contendo labels padrões e módulos ativos), `is_active` (boolean), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** 1:N com `Company`.
* **Constraints:** `slug` único e obrigatório.
* **Índices:** Índice único na coluna `slug`.
* **Regras Multiempresa:** Não se aplica.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Alterações de metadados críticos geram logs administrativos globais.

### FeatureDefinition
* **Responsabilidade:** Mapeia capacidades atômicas e limites da plataforma SaaS (ex: `whatsapp_reminders`, `max_professionals`).
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `code` (string, único), `name` (string), `description` (string), `feature_type` (enum: BOOLEAN, LIMIT), `default_value` (string), `created_at` (datetime).
* **Relacionamentos:** 1:N com `PlanFeature`.
* **Constraints:** `code` único e obrigatório.
* **Índices:** Índice único em `code`.
* **Regras Multiempresa:** Não se aplica.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Auditoria simples na alteração de definições.

### Plan
* **Responsabilidade:** Define os planos comerciais disponíveis (ex: Bronze, Prata, Ouro).
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `name` (string), `code` (string, único), `price_in_cents` (integer), `billing_cycle` (enum: MONTHLY, ANNUALLY), `is_active` (boolean), `created_at` (datetime).
* **Relacionamentos:** 1:N com `PlanFeature`, 1:N com `CompanySubscription`.
* **Constraints:** `code` único e obrigatório; `price_in_cents` não negativo.
* **Índices:** Índice único em `code`.
* **Regras Multiempresa:** Não se aplica.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Auditoria na alteração de precificação e criação de planos.

### PlanFeature
* **Responsabilidade:** Associa as definições de features e capacidades limites aos planos globais.
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `plan_id` (foreign key a `Plan`), `feature_id` (foreign key a `FeatureDefinition`), `value` (string - ex: 'true' para boolean ou '10' para limites), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Plan`, N:1 com `FeatureDefinition`.
* **Constraints:** Par `(plan_id, feature_id)` único.
* **Índices:** Índice composto em `(plan_id, feature_id)`.
* **Regras Multiempresa:** Não se aplica.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Alterações de associação geram logs de controle comercial.

### AddOn
* **Responsabilidade:** Representa recursos ou módulos que podem ser assinados à parte (ex: módulo financeiro avançado).
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `name` (string), `code` (string, único), `price_in_cents` (integer), `is_active` (boolean), `created_at` (datetime).
* **Relacionamentos:** 1:N com `CompanyAddOn`.
* **Constraints:** `code` único e obrigatório; `price_in_cents` maior ou igual a zero.
* **Índices:** Índice único em `code`.
* **Regras Multiempresa:** Não se aplica.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Auditoria de alteração de preço do add-on.

---

## 3. Área: Empresas

### Company
* **Responsabilidade:** Representa o Inquilino (Tenant) principal da plataforma SaaS.
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `name` (string), `trade_name` (string), `document_number` (string, CNPJ/CPF), `slug` (string, único), `segment_id` (foreign key a `Segment`), `is_active` (boolean), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Segment`, 1:N com todas as tabelas de escopo empresarial.
* **Constraints:** `slug` único e obrigatório; `document_number` obrigatório.
* **Índices:** Índice único em `slug`; índice em `document_number`.
* **Regras Multiempresa:** É o nó raiz de isolamento multiempresa.
* **Dados Sensíveis:** Dados fiscais e cadastrais (`document_number`, faturamento comercial).
* **Auditoria Necessária:** Toda criação ou inativação de empresa gera log administrativo global.

### Unit
* **Responsabilidade:** Gerencia locais físicos ou virtuais de atendimento da empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `name` (string), `timezone` (string), `phone` (string), `address_street` (string), `address_number` (string), `address_city` (string), `address_state` (string), `address_zip_code` (string), `is_active` (boolean), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`.
* **Constraints:** Chave estrangeira `company_id` obrigatória.
* **Índices:** Índice composto em `(company_id, id)`.
* **Regras Multiempresa:** Isolamento estrito de consultas e mutações pelo `company_id` do operador logado.
* **Dados Sensíveis:** Endereço físico e telefones de contato corporativos.
* **Auditoria Necessária:** Alterações de cadastro de filiais geram logs operacionais da empresa.

### CompanySubscription
* **Responsabilidade:** Registra a assinatura ativa e status de pagamento da empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `plan_id` (foreign key a `Plan`), `status` (enum: ACTIVE, PAST_DUE, CANCELED), `start_date` (date), `end_date` (date), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Plan`.
* **Constraints:** `company_id` obrigatório.
* **Índices:** Índice em `company_id`.
* **Regras Multiempresa:** Gerenciado no backend, filtrado pelo `company_id` autenticado.
* **Dados Sensíveis:** Histórico de status financeiro.
* **Auditoria Necessária:** **Sim, obrigatório.** Mudanças de plano e alteração de status geram logs permanentes de auditoria.

### CompanyAddOn
* **Responsabilidade:** Registra os add-ons contratados por uma empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `addon_id` (foreign key a `AddOn`), `status` (enum: ACTIVE, CANCELED), `purchased_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `AddOn`.
* **Constraints:** Par `(company_id, addon_id)` único para add-ons ativos.
* **Índices:** Índice composto em `(company_id, addon_id)`.
* **Regras Multiempresa:** Filtragem estrita por `company_id`.
* **Dados Sensíveis:** Dados de compras de recursos adicionais.
* **Auditoria Necessária:** **Sim, obrigatório.** Ativação e cancelamento de add-ons geram auditoria.

### CompanyFeature
* **Responsabilidade:** Guarda a configuração resolvida/sobrescrita de feature flags e limites específicos da empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `feature_id` (foreign key a `FeatureDefinition`), `custom_value` (string - sobrescreve o valor do plano), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `FeatureDefinition`.
* **Constraints:** Par `(company_id, feature_id)` único.
* **Índices:** Índice composto em `(company_id, feature_id)`.
* **Regras Multiempresa:** Isolamento absoluto.
* **Dados Sensíveis:** Não contém dados diretamente confidenciais, apenas limites.
* **Auditoria Necessária:** **Sim, obrigatório.** Mudanças em limites de recursos da empresa devem ser auditadas.

### CompanySetting
* **Responsabilidade:** Armazena configurações gerais de chave-valor de comportamento da empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `key` (string), `value` (string), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`.
* **Constraints:** Par `(company_id, key)` único.
* **Índices:** Índice composto em `(company_id, key)`.
* **Regras Multiempresa:** Filtros aplicados no banco pelo `company_id` contextual.
* **Dados Sensíveis:** Eventuais chaves de integrações configuradas pela empresa.
* **Auditoria Necessária:** Alterações de configurações sensíveis geram logs de auditoria.

### CompanyLabel
* **Responsabilidade:** Permite customizar terminologias de tela por empresa (sobrescrevendo o segmento).
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `original_term` (string - ex: 'professional'), `translated_value` (string - ex: 'Barbeiro', 'Terapeuta'), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`.
* **Constraints:** Par `(company_id, original_term)` único.
* **Índices:** Índice composto em `(company_id, original_term)`.
* **Regras Multiempresa:** Isolamento e filtragem pelo `company_id` do contexto.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Não necessária.

---

## 4. Área: Usuários

### User
* **Responsabilidade:** Cadastro global de identidades com credenciais de login.
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `email` (string, único), `password_hash` (string), `name` (string), `phone` (string), `is_active` (boolean), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** 1:N com `CompanyMembership`, 1:N com `CompanyInvitation`.
* **Constraints:** `email` único e obrigatório.
* **Índices:** Índice único em `email`.
* **Regras Multiempresa:** Não se aplica no cadastro global, mas a associação de escopo ocorre no Membership.
* **Dados Sensíveis:** `email`, `phone`, `password_hash`.
* **Auditoria Necessária:** Alterações cadastrais de e-mail e redefinições de senha geram auditoria.

### CompanyMembership
* **Responsabilidade:** Vincula o usuário global a uma empresa específica com status ativo/inativo e atribui perfil de acesso.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `user_id` (foreign key a `User`), `role_id` (foreign key a `Role`), `is_active` (boolean), `joined_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `User`, N:1 com `Role`.
* **Constraints:** Par `(company_id, user_id)` único.
* **Índices:** Índice composto em `(company_id, user_id)`.
* **Regras Multiempresa:** Middleware garante que as consultas de membros sejam filtradas pela empresa autenticada.
* **Dados Sensíveis:** Não contém dados diretos, apenas a associação de privilégios.
* **Auditoria Necessária:** **Sim, obrigatório.** Mudanças de privilégios, inativações e inclusão de membros devem ser auditadas.

### Role
* **Responsabilidade:** Perfis de acesso padrão ou customizados da empresa (ex: Admin, Recepcionista, Profissional).
* **Escopo:** Híbrido (Pode ser Global criado pelo sistema, ou Empresarial customizado por um cliente).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`, opcional/nulo para perfis padrão do sistema), `name` (string), `code` (string), `description` (string), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, 1:N com `RolePermission`.
* **Constraints:** Par `(company_id, code)` único.
* **Índices:** Índice em `company_id`.
* **Regras Multiempresa:** Busca filtra perfis globais (`company_id IS NULL`) OU perfis específicos da empresa autenticada.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Alterações de perfis customizados geram auditoria.

### Permission
* **Responsabilidade:** Representa capacidades funcionais granulares do sistema (ex: `appointments.create`).
* **Escopo:** Global.
* **Campos Conceituais:** `id` (UUID), `code` (string, único), `description` (string), `created_at` (datetime).
* **Relacionamentos:** 1:N com `RolePermission`.
* **Constraints:** `code` único e obrigatório.
* **Índices:** Índice em `code`.
* **Regras Multiempresa:** Não se aplica.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Não necessária.

### RolePermission
* **Responsabilidade:** Vincula perfis (Roles) a permissões específicas (Permissions).
* **Escopo:** Híbrido (segue o escopo do Role associado).
* **Campos Conceituais:** `id` (UUID), `role_id` (foreign key a `Role`), `permission_id` (foreign key a `Permission`), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Role`, N:1 com `Permission`.
* **Constraints:** Par `(role_id, permission_id)` único.
* **Índices:** Índice composto em `(role_id, permission_id)`.
* **Regras Multiempresa:** Segue as regras do perfil associado.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** **Sim, obrigatório.** Associação ou desassociação de permissões a perfis devem ser auditadas.

### CompanyInvitation
* **Responsabilidade:** Gerencia convites enviados a novos usuários para se integrarem a uma empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `email` (string), `role_id` (foreign key a `Role`), `token` (string, único), `status` (enum: PENDING, ACCEPTED, EXPIRED), `invited_by` (foreign key a `User`), `expires_at` (datetime), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Role`, N:1 com `User` (invited_by).
* **Constraints:** `company_id` obrigatório.
* **Índices:** Índice em `token`; índice composto em `(company_id, email)`.
* **Regras Multiempresa:** Isolamento estrito de envio e consulta com base no `company_id` do criador do convite.
* **Dados Sensíveis:** `email` do convidado.
* **Auditoria Necessária:** Registro de envio e aceitação de convites.

---

## 5. Área: Operação

### Customer
* **Responsabilidade:** Representa o cliente ou paciente. Tabela única para todos os segmentos.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `name` (string), `email` (string), `phone` (string), `document_number` (string, opcional), `birth_date` (date), `is_active` (boolean), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`.
* **Constraints:** `company_id` obrigatório.
* **Índices:** Índice composto em `(company_id, id)`; índice composto de busca em `(company_id, email)`.
* **Regras Multiempresa:** Isolamento absoluto. Não é permitida a leitura do cadastro de clientes entre empresas distintas.
* **Dados Sensíveis:** **Sim.** Dados de identificação pessoal (LGPD): e-mail, telefone, data de nascimento.
* **Auditoria Necessária:** Acessos e atualizações cadastrais sensíveis.
* **Pendente de Decisão / Regras Específicas:** *Não contém campos clínicos (sem prontuários ou diagnósticos).* Lógicas clínicas residirão em módulos separados (ex: fichas de evolução, prontuários de psicologia).

### Professional
* **Responsabilidade:** Prestador de serviços vinculado à empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `user_id` (foreign key a `User`, opcional/nulo caso não acesse o sistema), `name` (string), `email` (string), `phone` (string), `document_number` (string, opcional), `registration_number` (string, ex: CRM/CRP, opcional), `is_active` (boolean), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `User`.
* **Constraints:** `company_id` obrigatório.
* **Índices:** Índice composto em `(company_id, id)`.
* **Regras Multiempresa:** Isolamento estrito de visibilidade.
* **Dados Sensíveis:** Dados de contato pessoais e número de documentos/registros de classe.
* **Auditoria Necessária:** Cadastro e alteração de status.

### ProfessionalUnit
* **Responsabilidade:** Relaciona os locais físicos (unidades) nos quais o profissional atende.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `professional_id` (foreign key a `Professional`), `unit_id` (foreign key a `Unit`), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Professional`, N:1 com `Unit`.
* **Constraints:** Par `(professional_id, unit_id)` único. Todas as FKs devem pertencer à mesma empresa.
* **Índices:** Índice composto em `(company_id, professional_id, unit_id)`.
* **Regras Multiempresa:** Validação cruzada no backend impede a associação de unidades ou profissionais de outras empresas.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Alterações de locação de profissional.

### Service
* **Responsabilidade:** Cadastro de serviços ofertados pela empresa.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `name` (string), `description` (string), `duration_in_minutes` (integer), `price_in_cents` (integer), `is_active` (boolean), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`.
* **Constraints:** `duration_in_minutes` maior que zero; `price_in_cents` maior ou igual a zero; `company_id` obrigatório.
* **Índices:** Índice composto em `(company_id, id)`.
* **Regras Multiempresa:** O catálogo de serviços é restrito à empresa autenticada.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Alterações de preços e serviços.

### ProfessionalService
* **Responsabilidade:** Associa profissionais aos serviços que estão habilitados a prestar, permitindo valores ou durações específicas por profissional.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `professional_id` (foreign key a `Professional`), `service_id` (foreign key a `Service`), `custom_price_in_cents` (integer, opcional), `custom_duration_in_minutes` (integer, opcional), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Professional`, N:1 com `Service`.
* **Constraints:** Par `(professional_id, service_id)` único. Ambas as FKs devem pertencer à mesma empresa.
* **Índices:** Índice composto em `(company_id, professional_id, service_id)`.
* **Regras Multiempresa:** Validação no backend assegura o isolamento.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Não necessária.

### WorkingSchedule
* **Responsabilidade:** Define o horário de trabalho padrão recorrente do profissional por dia da semana e unidade.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `professional_id` (foreign key a `Professional`), `unit_id` (foreign key a `Unit`), `day_of_week` (integer - 0 a 6), `start_time` (time), `end_time` (time), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Professional`, N:1 com `Unit`.
* **Constraints:** `start_time` menor que `end_time`; `day_of_week` entre 0 e 6.
* **Índices:** Índice composto em `(company_id, professional_id, unit_id)`.
* **Regras Multiempresa:** Filtragem e validação rigorosas.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Alterações de horários de expediente dos prestadores.

### ScheduleBreak
* **Responsabilidade:** Cadastra intervalos fixos e recorrentes na rotina de trabalho (ex: almoço, café).
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `professional_id` (foreign key a `Professional`), `day_of_week` (integer - 0 a 6), `start_time` (time), `end_time` (time), `description` (string), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Professional`.
* **Constraints:** `start_time` menor que `end_time`.
* **Índices:** Índice composto em `(company_id, professional_id)`.
* **Regras Multiempresa:** Isolamento e validação de tenant no backend.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Não necessária.

### ScheduleBlock
* **Responsabilidade:** Registra bloqueios temporários ou excepcionais na agenda do profissional ou unidade (ex: feriados, férias, atestados médicos).
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `professional_id` (foreign key a `Professional`, opcional - se nulo, bloqueia toda a unidade), `unit_id` (foreign key a `Unit`), `start_datetime` (datetime), `end_datetime` (datetime), `reason` (string), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Professional`, N:1 com `Unit`.
* **Constraints:** `start_datetime` menor que `end_datetime`.
* **Índices:** Índice composto em `(company_id, professional_id, start_datetime)`.
* **Regras Multiempresa:** Filtragem estrita por `company_id`.
* **Dados Sensíveis:** Informações de folgas e ausências.
* **Auditoria Necessária:** Criação de bloqueios por atestado médico ou férias oficiais.

### Resource
* **Responsabilidade:** Representa recursos físicos necessários para a prestação dos serviços que precisam ser reservados (ex: sala de atendimento, cadeira de barbeiro, maca, equipamento laser).
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `unit_id` (foreign key a `Unit`), `name` (string), `description` (string), `is_active` (boolean), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Unit`, 1:N com `AppointmentResource`.
* **Constraints:** `company_id` obrigatório.
* **Índices:** Índice composto em `(company_id, unit_id)`.
* **Regras Multiempresa:** Isolamento e filtragem pelo `company_id` do operador logado.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Cadastro de recursos físicos da empresa.

---

## 6. Área: Agenda

### Appointment
* **Responsabilidade:** Armazena os agendamentos de serviços realizados.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `unit_id` (foreign key a `Unit`), `customer_id` (foreign key a `Customer`), `professional_id` (foreign key a `Professional`), `service_id` (foreign key a `Service`), `start_datetime` (datetime), `end_datetime` (datetime), `status` (enum: PENDING, CONFIRMED, CANCELED, COMPLETED, NO_SHOW), `cancellation_reason` (string, opcional), `notes` (string), `created_at` (datetime), `updated_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Unit`, N:1 com `Customer`, N:1 com `Professional`, N:1 com `Service`, 1:N com `AppointmentResource`, 1:N com `AppointmentStatusHistory`.
* **Constraints:** `start_datetime` menor que `end_datetime`; `company_id` obrigatório.
* **Índices:** Índice composto de concorrência em `(company_id, professional_id, start_datetime, end_datetime)`; índice em `(company_id, customer_id)`.
* **Regras Multiempresa:** Isolamento absoluto. Toda gravação ou leitura passa pelo `company_id` do contexto.
* **Dados Sensíveis:** Histórico de agendamentos do cliente.
* **Auditoria Necessária:** **Sim, obrigatório.** Mudanças críticas de status (cancelamentos, no-shows) geram registros na auditoria.

### AppointmentResource
* **Responsabilidade:** Vincula o agendamento aos recursos físicos que ele reserva para evitar conflitos de uso.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `appointment_id` (foreign key a `Appointment`), `resource_id` (foreign key a `Resource`), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Appointment`, N:1 com `Resource`.
* **Constraints:** Par `(appointment_id, resource_id)` único.
* **Índices:** Índice composto em `(company_id, appointment_id, resource_id)`.
* **Regras Multiempresa:** Validação cruzada garante que recursos da empresa B não sejam vinculados a agendamentos da empresa A.
* **Dados Sensíveis:** Não contém.
* **Auditoria Necessária:** Não necessária.

### AppointmentStatusHistory
* **Responsabilidade:** Histórico imutável de transição de estados do agendamento, registrando o autor da alteração.
* **Escopo:** Empresarial (Multi-tenant).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`), `appointment_id` (foreign key a `Appointment`), `from_status` (enum: NULL, PENDING, CONFIRMED, CANCELED, etc.), `to_status` (enum: PENDING, CONFIRMED, CANCELED, etc.), `changed_by` (foreign key a `User`, opcional - nulo se alterado pelo cliente público), `reason` (string, opcional), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `Appointment`, N:1 com `User` (changed_by).
* **Constraints:** `company_id` obrigatório.
* **Índices:** Índice composto em `(company_id, appointment_id)`.
* **Regras Multiempresa:** Filtros aplicados no banco pelo `company_id` contextual.
* **Dados Sensíveis:** Motivo de cancelamento escrito por operadores ou clientes.
* **Auditoria Necessária:** **Sim, obrigatório.** Essa tabela atua como histórico de auditoria fina de status da agenda.

---

## 7. Área: Auditoria

### AuditLog
* **Responsabilidade:** Tabela centralizada para registros imutáveis de auditoria de negócios sensíveis e segurança.
* **Escopo:** Híbrido (Pode ser Global para eventos de plataforma, ou Empresarial para eventos internos das empresas).
* **Campos Conceituais:** `id` (UUID), `company_id` (foreign key a `Company`, opcional - nulo se for log global da plataforma), `user_id` (foreign key a `User`, opcional - nulo se evento anônimo público), `action` (string - ex: 'medical_record.read', 'permission.change'), `entity_name` (string), `entity_id` (UUID), `previous_values` (JSON, opcional), `new_values` (JSON, opcional), `ip_address` (string), `user_agent` (string), `created_at` (datetime).
* **Relacionamentos:** N:1 com `Company`, N:1 com `User`.
* **Constraints:** Registro de apenas inserção (exclusão e atualização de linhas devem ser bloqueadas no banco por meio de triggers ou permissões de usuário de banco de dados).
* **Índices:** Índice composto em `(company_id, created_at)`; índice em `(company_id, user_id)`.
* **Regras Multiempresa:** Operadores de uma empresa A só podem recuperar logs onde `company_id` é igual ao de sua empresa ativa.
* **Dados Sensíveis:** **Sim.** Contém histórico de ações de usuários e eventuais dados sensíveis alterados (devem ser mascarados ao gravar no banco quando desnecessários).
* **Auditoria Necessária:** Toda leitura na própria tabela de auditoria deve gerar um log de acesso.

---

## 8. Decisões Pendentes e Próximos Passos
* *Pendente de decisão:* Definição das políticas de expiração e expurgo dos logs de auditoria e exclusão de contas LGPD.
* *Pendente de decisão:* Decidir se a tabela `AuditLog` residirá no banco PostgreSQL principal ou será migrada para uma solução de armazenamento de logs isolada ou banco de dados imutável em nuvem.
* *Pendente de decisão:* Definição do formato exato de criptografia para os prontuários médicos clínicos, que residirão em tabelas separadas a serem modeladas em fases futuras.
