# Documento de Requisitos do Produto (PRD) - Agenda Inteligente

Este documento detalha os requisitos de produto, fluxos, regras de negócio e a estratégia de evolução da Agenda Inteligente, em total alinhamento com as regras descritas na [Constituição Técnica](file:///c:/Users/Teste/Desktop/agenda-inteligente/docs/TECHNICAL_CONSTITUTION.md).

---

## 1. Visão do Produto
A **Agenda Inteligente** é uma plataforma SaaS multiempresa, modular, altamente configurável por segmento de atuação e totalmente responsiva. O sistema permite que prestadores de serviços gerenciem suas agendas, unidades de atendimento, profissionais, clientes e pagamentos. A plataforma foi projetada para se comportar como um núcleo universal expansível, adaptando-se dinamicamente a diferentes indústrias e planos por meio de configurações resolvidas, capacidades dinâmicas e módulos adicionais, sem acoplamento rígido de lógica no código.

---

## 2. Problema Resolvido
* **Ineficiência no Agendamento:** Agendas manuais ou sistemas rígidos que geram conflitos de horários, ociosidade de profissionais e no-shows frequentes.
* **Falta de Adaptabilidade por Segmento:** Ferramentas genéricas demais não atendem às especificidades de saúde (como prontuários na psicologia/nutrição) ou de serviços rápidos (como barbearias), enquanto ferramentas de nicho impedem a expansão das empresas para múltiplos ramos de atuação.
* **Complexidade Multiempresa:** Dificuldade em gerenciar múltiplos estabelecimentos ou unidades dentro da mesma organização com isolamento rigoroso de dados e controle granular de acessos.
* **Inconsistência Financeira e Operacional:** Condições de corrida na reserva de horários e falta de controle transacional sobre pagamentos e cancelamentos.

---

## 3. Proposta de Valor
* **Configuração Resolvida Sem Código Rígido:** A experiência da plataforma adapta-se de forma dinâmica a partir de configurações resolvidas que combinam políticas globais, segmento, plano, módulos adicionais, personalizações da empresa e permissões do usuário.
* **Acessibilidade Universal e Responsividade:** Funcionalidade ponta a ponta otimizada para qualquer dispositivo (desktop, tablet, celular, monitores amplos, telas touch, nas orientações vertical e horizontal).
* **Confiabilidade e Auditoria:** Operações financeiras, alterações críticas e acesso a dados sensíveis (como prontuários clínicos) são totalmente transacionais e auditados.

---

## 4. Perfis de Usuários
* **Super Administrador (Plataforma):** Gerencia planos globais, segmentos, módulos adicionais e monitora o ecossistema SaaS.
* **Dono/Administrador da Empresa:** Gerencia as configurações da empresa, unidades, profissionais cadastrados, faturamento, planos contratados, módulos extras e personalizações.
* **Profissional Prestador de Serviço:** Gerencia sua própria disponibilidade, visualiza seus agendamentos, edita seus dados cadastrais e preenche prontuários/fichas de atendimento (conforme suas capacidades).
* **Recepcionista/Atendente:** Gerencia a agenda geral da unidade, realiza novos agendamentos, check-ins, cancelamentos e pagamentos, com restrição estrita de visualização de prontuários clínicos.
* **Cliente/Paciente (Público):** Acessa a página de agendamento público da empresa, visualiza horários disponíveis em tempo real, agenda serviços, efetua pagamentos e recebe notificações/lembretes.

---

## 5. Núcleo Universal
A plataforma possui um núcleo de funcionalidades comuns a todos os estabelecimentos, composto por:
* **Empresas:** Cadastro e isolamento lógico de cada cliente do SaaS.
* **Unidades:** Suporte a múltiplos locais físicos ou virtuais de atendimento sob a mesma empresa.
* **Usuários:** Cadastro de operadores com credenciais distintas de acesso.
* **Permissões:** Controle granular baseado em capacidades (ex: `appointments.create`, `medical_records.read`).
* **Clientes ou Pacientes:** Registro centralizado de histórico de atendimentos e dados cadastrais.
* **Profissionais:** Gerenciamento dos prestadores de serviço vinculados.
* **Serviços:** Catálogo de serviços oferecidos com preço, duração e regras de agendamento.
* **Disponibilidade:** Regras dinâmicas de horários de funcionamento, folgas, férias e bloqueios.
* **Agenda:** Painel de visualização interno de agendamentos por profissional/unidade.
* **Agendamento Público:** Portal do cliente para autoatendimento e reservas online.
* **Lembretes:** Envio automático de avisos sobre a proximidade do atendimento.
* **WhatsApp:** Integração abstrata para comunicação ativa e lembretes interativos.
* **Follow-up:** Mensagens automáticas pós-atendimento para fidelização ou feedback.
* **Formulários:** Criação de fichas cadastrais, anamnese ou checklists personalizados.
* **Pagamentos:** Processamento financeiro transacional (adiantamentos, pagamentos no local).
* **Pacotes:** Venda e controle de pacotes de sessões/serviços recorrentes.
* **Assinaturas:** Planos recorrentes integrados para cobrança automática.
* **Lista de Espera:** Fila de espera inteligente para encaixes em caso de cancelamento.
* **Relatórios:** Dashboards operacionais e estatísticas de faturamento/ocupação.
* **Auditoria:** Registro imutável de transações financeiras, acessos clínicos e alterações críticas.
* **Módulos Adicionais:** Funcionalidades opcionais ativadas sob demanda.
* **Configuração por Segmento:** Parâmetros padrão específicos de cada mercado de atuação.
* **Personalização por Empresa:** Customizações visuais (temas, logo) e regras específicas permitidas.
* **Interface Responsiva:** Adequação fluida de layouts.
* **PWA:** Suporte a Progressive Web App para instalação rápida e uso simplificado.

---

## 6. Recursos por Segmento
Para evitar lógica acoplada no código (como `if segment === 'barbershop'`), a especificação dos segmentos baseia-se na ativação de capacidades, labels personalizadas e formulários específicos dinamicamente associados à configuração resolvida.

### Segmentos Iniciais
* **Barbearia:**
  * Foco em agendamento rápido por profissional e serviços estéticos masculinos.
  * Módulos habilitados: Controle de comissões, vendas de produtos (pomadas, óleos), pacotes promocionais.
  * Labels dinâmicas: "Profissional" mapeado para "Barbeiro", "Cliente" mapeado para "Cliente".
* **Psicologia:**
  * Foco em sessões recorrentes, prontuários clínicos criptografados e alta privacidade.
  * Módulos habilitados: Prontuário Clínico (com controle rígido de visualização e assinatura digital), Ficha de Anamnese.
  * Labels dinâmicas: "Profissional" mapeado para "Psicólogo/Terapeuta", "Cliente" mapeado para "Paciente".
* **Nutrição:**
  * Foco em agendamento clínico, acompanhamento antropométrico e planos alimentares.
  * Módulos habilitados: Registro de Evolução Clínica (Antropometria, Bioimpedância), Formulário de Recordatório Alimentar.
  * Labels dinâmicas: "Profissional" mapeado para "Nutricionista", "Cliente" mapeado para "Paciente/Cliente".

### Segmentos Futuros (Roadmap)
Os segmentos abaixo serão integrados por meio da mesma infraestrutura de feature flags e configurações flexíveis:
* **Clínicas** (Foco em agendamento multi-profissional, faturamento de convênios).
* **Dentistas** (Odontograma digital e orçamentos complexos).
* **Médicos** (Receituários controlados, integração com barramento de assinaturas digitais).
* **Fisioterapeutas** (Acompanhamento de evolução física e pacotes de reabilitação).
* **Estética** (Fichas de anamnese corporal/facial, controle de lotes de produtos e equipamentos).
* **Salões** (Comissões multi-serviços, agendamento simultâneo de múltiplos profissionais).
* **Pet shops** (Perfil do pet associado ao tutor, controle de táxi-dog).
* **Veterinárias** (Ficha médica do animal, controle de vacinas e internações).

---

## 7. Módulos Adicionais
São extensões opcionais ativadas por plano ou adquiridas separadamente (Add-ons):
* **Prontuário Eletrônico Avançado:** Cadastro clínico altamente seguro e restrito a profissionais de saúde.
* **Faturamento e Finanças Avançadas:** Gestão de fluxo de caixa ampliada, repasses de comissão e integração com emissão de notas fiscais.
* **Módulo de Venda de Produtos:** Controle de estoque básico integrado ao fluxo de fechamento de atendimento.
* **Assinaturas e Recorrência:** Gestão automática de mensalidades para planos de fidelidade.

---

## 8. Requisitos Funcionais (RF)
* **RF01 - Isolamento Multiempresa:** O sistema deve garantir que usuários só possam visualizar, atualizar ou interagir com registros associados ao seu próprio `company_id`.
* **RF02 - Configuração Dinâmica Resolvida:** O backend deve resolver a configuração ativa da empresa aplicando a hierarquia: (1) padrões globais -> (2) segmento -> (3) plano -> (4) módulos adicionais -> (5) personalizações da empresa -> (6) permissões do usuário.
* **RF03 - Cadastro e Controle de Unidades:** Permitir o gerenciamento de múltiplos locais físicos por empresa.
* **RF04 - Agendamento Público:** Oferecer uma página pública para reserva rápida, respeitando bloqueios e capacidades do profissional em tempo real.
* **RF05 - Gestão de Disponibilidade:** Permitir a parametrização de agendas de profissionais, incluindo exceções temporárias, bloqueios e fusos horários.
* **RF06 - Notificações de Lembrete:** Disparar lembretes via e-mail ou WhatsApp com base em políticas agendadas de antecedência.
* **RF07 - Pagamentos Integrados:** Permitir pagamento parcial ou total no momento do agendamento online.
* **RF08 - Auditoria de Operações:** Registrar logs permanentes de ações financeiras, acessos clínicos (prontuários) e modificações de privilégios.
* **RF09 - Formulários Customizados:** Permitir a criação de formulários que se anexam aos agendamentos ou perfis de clientes.

---

## 9. Requisitos Não Funcionais (RNF)
* **RNF01 - Multi-tenant:** Arquitetura lógica multiempresa de banco de dados único e isolamento garantido no backend em todas as queries.
* **RNF02 - Design Não Acoplado:** Proibição do acoplamento rígido de segmentos (como condicionais baseados em strings estáticas de segmento).
* **RNF03 - Responsividade Fluida:** Interface utilizável em todas as resoluções (celular a monitores ultra-wide), compatível com toques na tela (touch events) e rotação de tela (vertical/horizontal).
* **RNF04 - Suporte PWA:** Capacidade de ser instalado e fixado na tela inicial do dispositivo móvel.
* **RNF05 - Acessibilidade:** Conformidade mínima com o nível AA da WCAG 2.2 para os fluxos centrais (agendamento interno e público).
* **RNF06 - Alta Disponibilidade e Consistência:** Utilização de mecanismos transacionais para evitar reservas duplicadas no mesmo horário por concorrência.
* **RNF07 - Tipagem Estrita:** Uso exclusivo de TypeScript estrito, sem utilização de `any` no código.

---

## 10. Regras Multiempresa
* **Isolamento Absoluto:** Qualquer acesso (leitura, escrita, exclusão ou exportação) deve filtrar obrigatoriamente por `company_id` recuperado do contexto autenticado.
* **Proibição de Company ID Externo:** Nunca confiar em `company_id` recebido por parâmetros de rota, query strings ou corpo da requisição enviados pelo cliente nas rotas autenticadas.
* **Validação de Relacionamentos:** Qualquer associação entre entidades (ex: vincular profissional a serviço) deve garantir que ambos os registros pertençam ao mesmo `company_id`.

---

## 11. Requisitos de Segurança
* **Autenticação Segura:** Autenticação baseada em token com expiração obrigatória e verificação rigorosa de vínculo com a empresa ativa.
* **Gestão de Segredos:** Credenciais, tokens de API e variáveis confidenciais devem residir estritamente em segredos do ambiente ou cofre dedicado.
* **Defesas contra Vulnerabilidades:** Proteção ativa no backend contra injeções de SQL/NoSQL, CSRF, XSS, uploads maliciosos e mass assignment.
* **Rate Limiting:** Aplicação de limites de requisições em rotas críticas (como login e agendamento público) para evitar abusos e ataques de força bruta.

---

## 12. Requisitos de Privacidade (LGPD)
* **Tratamento de Dados Clínicos:** Prontuários eletrônicos e anamneses são estritamente restritos. Nenhum operador de recepção terá acesso aos dados clínicos sem delegação explícita e justificada.
* **Rastreabilidade de Acesso Clínico:** Toda abertura ou edição de histórico clínico deve disparar logs de auditoria detalhados (quem, quando, contexto).
* **Anonimização e Exclusão:** Suporte a fluxos de eliminação de dados pessoais de clientes/pacientes sob demanda, conforme os princípios de necessidade da LGPD.

---

## 13. Requisitos de Responsividade
* **Mobile-first Design:** Toda tela criada deve ser desenhada considerando em primeiro lugar a facilidade de uso em dispositivos móveis de tela pequena (celulares).
* **Touch-friendly:** Botões e áreas clicáveis devem respeitar as dimensões recomendadas para toque de dedos, sem colisões acidentais.
* **Adaptabilidade de Orientação:** Suporte automático para mudança de orientação vertical (portrait) para horizontal (landscape).
* **Controle de Visualização de Tabelas:** Listas e tabelas extensas devem se transformar em cards empilhados em telas móveis menores.

---

## 14. Critérios de Aceitação Gerais
* Toda funcionalidade implementada deve passar no fluxo obrigatório (desde definição de regras, contratos, migrations, backend, frontend, testes de isolamento multiempresa e segurança, acessibilidade e documentação).
* Os testes de regressão automatizados devem passar em 100% dos casos.
* Não deve haver regressão na conformidade multiempresa (usuários da empresa A nunca devem ver dados da empresa B).

---

## 15. Itens Fora do MVP
* Integração direta com convênios médicos e faturamento TISS/TUSS.
* Prontuários avançados com odontograma visual dinâmico.
* Gateway de pagamento internacional multi-moeda (apenas moedas e taxas nacionais no MVP).
* Aplicativos nativos para lojas iOS e Android (foco exclusivo em PWA no MVP).

---

## 16. Roadmap de Alto Nível
* **Fase 1:** Configuração da infraestrutura, documentações, e modelagem inicial do banco de dados com isolamento multiempresa.
* **Fase 2:** Implementação do núcleo de autenticação, controle de acessos (RBAC/Capacidades) e regras de empresa/unidade.
* **Fase 3:** Cadastro de profissionais, serviços e agenda interna.
* **Fase 4:** Portal de agendamento público e integração de notificações (WhatsApp).
* **Fase 5:** Módulo financeiro, pagamentos online, assinaturas e pacotes.
* **Fase 6:** Módulos específicos de segmentos iniciais (prontuários na psicologia/nutrição e comissões/produtos na barbearia).
* **Fase 7:** Validações finais de acessibilidade, responsividade, auditoria geral e publicação.
* **Fases Futuras:** Inclusão de novos segmentos (Odonto, Veterinária, etc.) e integrações externas avançadas.
