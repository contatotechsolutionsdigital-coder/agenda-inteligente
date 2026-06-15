# Plano de Implementação (IMPLEMENTATION_PLAN.md) - Agenda Inteligente

Este documento descreve o plano de implementação incremental do MVP (Minimum Viable Product) da **Agenda Inteligente**. O MVP terá foco inicial em barbearias, mas toda a arquitetura será estruturada de forma flexível para acomodar os segmentos de psicologia e nutrição em fases posteriores.

As fases foram desenhadas para serem pequenas, independentes e verificáveis, respeitando a regra de separação rigorosa de conceitos (por exemplo, autenticação, agenda interna e WhatsApp estão alocados em fases distintas).

---

## Estrutura de Fases do MVP

### Fase 1: Fundação do Projeto e Estrutura Inicial
* **Objetivo:** Estabelecer a infraestrutura básica do projeto, padrões de código e pipelines de verificação estática.
* **Escopo:**
  * Configuração do repositório monorepo (`backend/` e `frontend/`).
  * Configuração do TypeScript em modo estrito, linters (ESLint), formatadores (Prettier).
  * Setup inicial das ferramentas de teste (Jest/Vitest).
  * Criação do arquivo de variáveis de ambiente de exemplo `.env.example`.
* **Fora do Escopo:** Criação de tabelas de banco de dados, fluxos de autenticação, telas de usuário ou qualquer lógica de negócios.
* **Dependências:** Nenhuma.
* **Entidades:** Nenhuma.
* **Endpoints Previstos:** `/health` (verificação simples de saúde do servidor).
* **Telas Previstas:** Nenhuma.
* **Permissões:** Nenhuma.
* **Riscos:** Incompatibilidade inicial entre configurações de lint do frontend e backend. Mitigado usando pacotes isolados de configuração.
* **Testes Obrigatórios:**
  * Teste unitário básico para verificar a saúde e conectividade do servidor do backend.
* **Critérios de Aceitação:**
  * O comando de lint e formatação deve passar sem erros no frontend e backend.
  * O endpoint `/health` deve responder com status 200 OK.
* **Documentação a Atualizar:** [ARCHITECTURE.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/ARCHITECTURE.md) (definição da estrutura de pastas).

---

### Fase 2: Gestão Multiempresa (Tenants), Unidades e Planos
* **Objetivo:** Criar a fundação lógica para o isolamento multiempresa e a gestão geográfica (unidades) e contratual (planos).
* **Escopo:**
  * Modelagem e criação da migração das tabelas `companies`, `units` e `plans`.
  * Criação das rotas e lógica de backend para cadastrar empresas, unidades de atendimento e associar planos.
  * Proteção no backend para garantir que as unidades cadastradas sejam sempre vinculadas à empresa correta.
* **Fora do Escopo:** Autenticação de usuários, login, agenda ou qualquer interface visual.
* **Dependências:** Fase 1 concluída.
* **Entidades:** `Company`, `Unit`, `Plan`.
* **Endpoints Previstos:**
  * `POST /api/v1/companies` (registro inicial da empresa - fluxo administrativo global).
  * `GET /api/v1/units` (listagem de unidades da empresa).
  * `POST /api/v1/units` (cadastro de nova unidade).
* **Telas Previstas:** Nenhuma (interação exclusiva via API administrativa nesta fase).
* **Permissões:** Apenas super administradores da plataforma podem criar planos e registrar empresas iniciais.
* **Riscos:** Falha no isolamento inicial das unidades. Mitigado incluindo a checagem obrigatória do ID da empresa em todas as operações de unidade.
* **Testes Obrigatórios:**
  * Teste de integração de criação de unidade associada a uma empresa específica.
  * Teste de violação de multiempresa (impedir leitura/escrita de unidade de outra empresa).
* **Critérios de Aceitação:**
  * Toda unidade criada deve conter a obrigatoriedade de chave estrangeira com a tabela `companies`.
  * Não deve ser possível recuperar unidades de uma empresa B a partir de chamadas associadas à empresa A.
* **Documentação a Atualizar:** [DATABASE_MODEL.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/DATABASE_MODEL.md) (modelo inicial das entidades de empresas e unidades).

---

### Fase 3: Autenticação, Usuários, Perfis e Vínculos
* **Objetivo:** Implementar o controle de usuários, fluxos de login, geração de tokens JWT e associação (vínculo) de usuários a empresas específicas.
* **Escopo:**
  * Criação das tabelas de `users` e `user_company_attachments` (vínculos).
  * Fluxo de autenticação: login (com hash de senha seguro via bcrypt), refresh token e logout.
  * Middleware de autenticação que injeta o usuário autenticado e a empresa ativa (`company_id`) no contexto da requisição do backend.
* **Fora do Escopo:** Agendamentos, disponibilidade de profissionais, configuração por segmento e envio de mensagens.
* **Dependências:** Fase 2 concluída.
* **Entidades:** `User`, `UserCompanyAttachment`.
* **Endpoints Previstos:**
  * `POST /api/v1/auth/login` (autenticação de usuário).
  * `POST /api/v1/auth/refresh` (renovação de token).
  * `GET /api/v1/users/me` (perfil do usuário logado).
* **Telas Previstas:**
  * Tela de Login.
  * Tela de Recuperação de Senha.
* **Permissões:** Rotas públicas para login; rotas protegidas exigem token de autenticação válido.
* **Riscos:** Vazamento de tokens JWT ou senhas em texto plano. Mitigado usando bcrypt e cookies seguros ou cabeçalhos de autorização com HTTPS.
* **Testes Obrigatórios:**
  * Testes de fluxo feliz de autenticação e validação de credenciais inválidas.
  * Teste para garantir que o middleware injeta corretamente o `company_id` autenticado na requisição.
* **Critérios de Aceitação:**
  * Senhas nunca devem ser persistidas em texto puro no banco de dados.
  * Tentativas de requisição protegida sem token válido devem receber HTTP 401 Unauthorized.
* **Documentação a Atualizar:** [SECURITY_MODEL.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/SECURITY_MODEL.md) (padrões de segurança de sessão e tokens).

---

### Fase 4: Segmentos e Configuração Dinâmica Resolvida
* **Objetivo:** Implementar o motor de configurações da plataforma para resolver parâmetros, labels e recursos sem condicionais rígidas (como `if segment === 'barbershop'`).
* **Escopo:**
  * Criação do modelo de configurações por segmento e personalizações da empresa.
  * Serviço de resolução no backend (`ConfigurationResolver`) que une: padrões globais -> configurações do segmento (ex: Barbearia) -> limites do plano -> customizações da empresa -> capacidades do usuário.
  * Retorno unificado das configurações para o frontend para alteração dinâmica de labels (ex: "Cliente" para barbearias, "Paciente" para psicologia).
* **Fora do Escopo:** Lógicas complexas de faturamento, agendamentos reais ou controle de agenda.
* **Dependências:** Fase 3 concluída.
* **Entidades:** `Segment`, `CompanyConfiguration`.
* **Endpoints Previstos:**
  * `GET /api/v1/companies/configuration/resolved` (recupera a configuração unificada resolvida no backend).
  * `PUT /api/v1/companies/configuration` (permite ao administrador alterar configurações de sua empresa).
* **Telas Previstas:**
  * Tela de Configurações da Empresa (personalização básica).
* **Permissões:** `company.settings.manage`.
* **Riscos:** Lentidão na consulta e fusão dinâmica de configurações. Mitigado projetando uma estrutura de dados de chave-valor simples e cache do resultado no backend.
* **Testes Obrigatórios:**
  * Teste unitário do `ConfigurationResolver` validando a hierarquia de precedência de configurações.
  * Teste de isolamento multiempresa na gravação de configurações.
* **Critérios de Aceitação:**
  * Mudanças de segmento de "Barbearia" para "Psicologia" devem alterar as labels retornadas na API de forma dinâmica sem necessidade de alteração de código.
* **Documentação a Atualizar:** [PERMISSIONS_MODEL.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/PERMISSIONS_MODEL.md) e [PRODUCT_REQUIREMENTS.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/PRODUCT_REQUIREMENTS.md) (regras de configurações resolvidas).

---

### Fase 5: Cadastros de Clientes, Profissionais e Serviços
* **Objetivo:** Criar as entidades operacionais básicas necessárias para viabilizar qualquer agendamento na plataforma.
* **Escopo:**
  * Criação das migrações e tabelas de `customers`, `professionals` e `services`.
  * Lógica de CRUD para cada entidade vinculada estritamente ao `company_id` autenticado.
  * Associação de profissionais a serviços e a unidades (pertencentes à mesma empresa).
* **Fora do Escopo:** Definição de horários de trabalho, controle de agenda ou agendamento público.
* **Dependências:** Fase 4 concluída.
* **Entidades:** `Customer`, `Professional`, `Service`.
* **Endpoints Previstos:**
  * `POST/GET/PUT /api/v1/customers` (gestão de clientes/pacientes).
  * `POST/GET/PUT /api/v1/professionals` (gestão de profissionais).
  * `POST/GET/PUT /api/v1/services` (gestão de serviços).
* **Telas Previstas:**
  * Listagem e Cadastro de Clientes.
  * Listagem e Cadastro de Profissionais.
  * Listagem e Cadastro de Serviços.
* **Permissões:**
  * `customers.read/write`
  * `professionals.read/write`
  * `services.read/write`
* **Riscos:** Associação de um profissional de uma empresa A a um serviço de uma empresa B. Mitigado validando no backend se todas as entidades vinculadas pertencem ao mesmo `company_id`.
* **Testes Obrigatórios:**
  * Testes de CRUD com validação estrita de isolamento multiempresa.
  * Teste de tentativa de vinculação de profissional de outra empresa (deve retornar erro 400/403).
* **Critérios de Aceitação:**
  * Todas as operações de leitura/escrita devem rejeitar `company_id` enviado externamente e usar o do contexto autenticado.
* **Documentação a Atualizar:** [DATABASE_MODEL.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/DATABASE_MODEL.md) (diagrama físico atualizado com clientes, profissionais e serviços).

---

### Fase 6: Horários de Trabalho, Disponibilidade e Agenda Interna
* **Objetivo:** Implementar o calendário de disponibilidade dos profissionais e a interface interna de agendamento e visualização por atendentes e administradores.
* **Escopo:**
  * Criação das tabelas de `work_schedules` (horários fixos e exceções de profissionais) e `appointments` (reservas de horários).
  * Motor de cálculo de disponibilidade no backend que cruza horários de trabalho, bloqueios e agendamentos existentes.
  * CRUD de agendamento interno pela recepção/administrador.
* **Fora do Escopo:** Agendamento público pelo cliente final, integrações externas (WhatsApp) e lembretes.
* **Dependências:** Fase 5 concluída.
* **Entidades:** `WorkSchedule`, `Appointment`.
* **Endpoints Previstos:**
  * `GET /api/v1/appointments` (listagem de agenda interna com filtros de profissional/dia/unidade).
  * `POST /api/v1/appointments` (criação de agendamento interno).
  * `GET /api/v1/professionals/{id}/availability` (retorna horários livres de um profissional).
* **Telas Previstas:**
  * Painel da Agenda Interna (calendário por profissional/sala).
  * Modal/Tela de Novo Agendamento Interno.
* **Permissões:**
  * `appointments.read`
  * `appointments.create`
  * `appointments.update`
* **Riscos:** Duas atendentes reservarem o mesmo profissional no mesmo minuto (condição de corrida). Mitigado usando transações de banco com locks no cálculo e inserção.
* **Testes Obrigatórios:**
  * Teste de concorrência com acessos simultâneos criando agendamentos para o mesmo horário (garantir que apenas um passe).
  * Teste de isolamento de consultas de agenda entre empresas.
* **Critérios de Aceitação:**
  * A API deve recusar reservas que conflitem com horários de trabalho ou reservas existentes do profissional.
* **Documentação a Atualizar:** [ARCHITECTURE.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/ARCHITECTURE.md) (seção de lógica transacional e concorrência).

---

### Fase 7: Agendamento Público e Confirmação
* **Objetivo:** Disponibilizar a interface para que o cliente final agende serviços online de forma simplificada, sem necessidade de autenticação administrativa prévia.
* **Escopo:**
  * Rota pública para visualização de profissionais, serviços e horários disponíveis baseada no link da empresa (slug da empresa, ex: `agenda.smart/barbearia-do-ze`).
  * Processamento do agendamento solicitado pelo cliente.
  * Fluxo de status do agendamento (`PENDENTE`, `CONFIRMADO`, `CANCELADO`).
* **Fora do Escopo:** Integração de WhatsApp, envio de lembretes ativos e painel financeiro de pagamentos online.
* **Dependências:** Fase 6 concluída.
* **Entidades:** `Appointment` (adição de campos de identificador público e status).
* **Endpoints Previstos:**
  * `GET /api/v1/public/companies/{slug}/availability` (retorna disponibilidade pública).
  * `POST /api/v1/public/companies/{slug}/appointments` (realiza reserva pública).
* **Telas Previstas:**
  * Portal de Agendamento Público (Mobile-First para cliente final).
  * Tela de Sucesso do Agendamento.
* **Permissões:** Rota pública (sem exigência de token JWT administrativo), protegida por rate limiting.
* **Riscos:** Ataques de bots reservando horários falsos em massa. Mitigado com rate limiting por IP e validação de captcha/campos obrigatórios de contato.
* **Testes Obrigatórios:**
  * Teste de limite de requisições (rate limiting) na rota pública de agendamento.
  * Teste para garantir que o agendamento público respeita o fuso horário da unidade da empresa.
* **Critérios de Aceitação:**
  * Agendamentos criados publicamente devem entrar com status padrão configurado (ex: `CONFIRMADO` direto para barbearia ou `PENDENTE` dependendo do segmento/configuração).
* **Documentação a Atualizar:** [API_CONVENTIONS.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/API_CONVENTIONS.md) (convenções de rotas públicas vs. privadas).

---

### Fase 8: WhatsApp, Lembretes e Fila de Envio
* **Objetivo:** Desenvolver o mecanismo de envio automático de lembretes e confirmações por WhatsApp através de integrações e adaptadores seguros.
* **Escopo:**
  * Interface abstrata (`MessagingGateway`) para o envio de mensagens, desacoplada de fornecedores específicos.
  * Criação da tabela de fila de mensagens `notification_queue` para resiliência e controle de concorrência.
  * Job em segundo plano (background worker) para processar e enviar lembretes com controle de tentativas (retries) e idempotência.
* **Fora do Escopo:** Painéis estatísticos complexos ou faturamento.
* **Dependências:** Fase 7 concluída.
* **Entidades:** `NotificationQueue`.
* **Endpoints Previstos:**
  * `POST /api/v1/companies/whatsapp/test-send` (envio de mensagem de teste pelo administrador).
* **Telas Previstas:**
  * Configurações de Mensagens e Lembretes (antecedência do envio, templates).
* **Permissões:** `company.settings.manage`.
* **Riscos:** Envio duplicado de mensagens devido a falhas do webhook ou reexecução do job. Mitigado gravando o estado da mensagem e usando IDs de idempotência únicos na fila.
* **Testes Obrigatórios:**
  * Teste com mock da API do WhatsApp simulando falhas de timeout, retentativas e sucesso.
  * Teste de idempotência (garantir que a reexecução de um job não envie duas mensagens).
* **Critérios de Aceitação:**
  * O envio de lembretes deve ocorrer nas horas exatas parametrizadas sem bloquear o funcionamento de outras rotas do backend.
* **Documentação a Atualizar:** [SECURITY_MODEL.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/SECURITY_MODEL.md) (logs e proteção de dados em canais externos).

---

### Fase 9: Dashboard Operacional Básico e Auditoria Essencial
* **Objetivo:** Oferecer uma visão geral do dia para a empresa (dashboard operacional) e consolidar os registros de auditoria exigidos para encerramento do MVP.
* **Escopo:**
  * Criação do dashboard operacional com totalizadores (atendimentos do dia, cancelamentos, taxa de comparecimento).
  * Implementação da tabela `audit_logs` que registra modificações sensíveis, acessos a dados e alterações de privilégios.
  * Revisão e auditoria de todos os fluxos críticos de multiempresa criados nas fases anteriores.
* **Fora do Escopo:** BI avançado de faturamento a longo prazo, gráficos complexos de projeções.
* **Dependências:** Fase 8 concluída.
* **Entidades:** `AuditLog`.
* **Endpoints Previstos:**
  * `GET /api/v1/dashboard/summary` (indicadores rápidos do dia).
  * `GET /api/v1/audit-logs` (logs de auditoria da empresa).
* **Telas Previstas:**
  * Dashboard Principal (visão inicial ao logar).
  * Painel de Visualização de Logs de Auditoria.
* **Permissões:**
  * `dashboard.read`
  * `audit_logs.read` (restrito a donos/administradores da empresa).
* **Riscos:** Exposição de dados de auditoria de uma empresa para outra. Mitigado aplicando rigorosamente o filtro por `company_id` do usuário logado na busca de logs de auditoria.
* **Testes Obrigatórios:**
  * Teste de isolamento multiempresa na consulta de logs de auditoria.
  * Teste de integridade de log (garantir que nenhuma operação de escrita falhe por conta de erro de gravação na tabela de auditoria - fallback controlado).
* **Critérios de Aceitação:**
  * Operações financeiras iniciais (se houver) ou cancelamentos devem obrigatoriamente gerar um registro correspondente na tabela `audit_logs`.
* **Documentação a Atualizar:** [TECHNICAL_CONSTITUTION.md](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/TECHNICAL_CONSTITUTION.md) (preenchimento da checklist de encerramento do MVP).
