# Constituição Técnica e Regras Obrigatórias de Desenvolvimento

Estas regras são obrigatórias para qualquer implementação, correção, refatoração ou decisão arquitetural realizada no projeto.

Nenhuma funcionalidade deve ser considerada pronta apenas porque está visualmente funcionando.

---

# 1. Princípios gerais

1. Implementar apenas uma fase ou funcionalidade por vez.

2. Não antecipar funcionalidades pertencentes a fases futuras.

3. Antes de iniciar uma implementação, analisar:

   * objetivo da fase;
   * escopo permitido;
   * arquivos que serão afetados;
   * riscos de segurança;
   * regras de negócio;
   * impacto no banco de dados;
   * testes necessários;
   * critérios de conclusão.

4. Não modificar funcionalidades fora do escopo da fase atual, salvo quando estritamente necessário para corrigir uma dependência direta.

5. Não realizar refatorações amplas durante a implementação de uma funcionalidade específica.

6. Não apagar arquivos, funcionalidades, tabelas, campos ou códigos existentes sem autorização explícita.

7. Não substituir uma implementação funcional apenas por preferência estética ou pessoal.

8. Toda decisão estrutural importante deve ser documentada.

9. Evitar soluções temporárias que criem dívida técnica sem registro.

10. Quando uma solução temporária for inevitável, criar uma anotação técnica contendo:

    * motivo;
    * risco;
    * solução definitiva esperada;
    * prioridade;
    * impacto.

---

# 2. Fluxo obrigatório de implementação

Toda funcionalidade deve seguir esta ordem:

1. compreender o requisito;
2. definir regras de negócio;
3. identificar permissões;
4. definir contratos e tipos;
5. modelar ou atualizar o banco;
6. criar migration nova, quando necessária;
7. implementar domínio e casos de uso;
8. implementar infraestrutura;
9. implementar API;
10. implementar interface;
11. criar ou atualizar testes;
12. validar segurança;
13. validar isolamento multiempresa;
14. validar responsividade;
15. validar acessibilidade;
16. atualizar documentação;
17. executar testes automatizados;
18. verificar manualmente no navegador;
19. registrar limitações conhecidas;
20. somente então considerar a funcionalidade concluída.

É proibido pular etapas silenciosamente.

---

# 3. Critério universal de conclusão

Uma funcionalidade só poderá ser marcada como pronta quando possuir, conforme aplicável:

* implementação de backend;
* implementação de frontend;
* regras de negócio;
* autorização;
* validação de entrada;
* tratamento de erros;
* migration;
* isolamento por empresa;
* testes unitários;
* testes de integração;
* testes de autorização;
* testes de isolamento multiempresa;
* testes de interface;
* documentação;
* auditoria;
* métricas ou logs necessários;
* verificação em desktop;
* verificação em tablet;
* verificação em celular;
* verificação manual no navegador;
* estados de carregamento;
* estados vazios;
* estados de erro;
* mensagens compreensíveis para o usuário.

“Funcionou na minha máquina” não é critério de conclusão.

---

# 4. Arquitetura

1. Manter separação clara entre:

   * domínio;
   * casos de uso;
   * infraestrutura;
   * banco de dados;
   * API;
   * interface;
   * integrações externas.

2. As regras de negócio não podem depender diretamente de:

   * banco de dados;
   * WhatsApp;
   * gateways de pagamento;
   * bibliotecas de interface;
   * frameworks externos;
   * serviços de terceiros.

3. Utilizar interfaces, portas ou contratos para dependências externas.

4. Implementações externas devem ser conectadas por adaptadores.

5. Não chamar diretamente serviços externos dentro de entidades, regras de domínio ou casos de negócio centrais.

6. Evitar lógica de negócio em:

   * controllers;
   * componentes React;
   * rotas;
   * middlewares;
   * repositórios;
   * migrations.

7. Controllers devem:

   * receber a requisição;
   * validar o contrato;
   * obter o contexto autenticado;
   * chamar o caso de uso;
   * transformar a resposta.

8. Repositórios devem cuidar apenas da persistência e recuperação dos dados.

9. Componentes de interface não devem decidir regras empresariais sensíveis.

10. Regras que determinam preço, permissão, disponibilidade, cobrança, prontuário ou auditoria devem ser validadas no backend.

---

# 5. Multiempresa e isolamento de dados

1. Toda entidade empresarial deve possuir `company_id`, salvo entidades comprovadamente globais da plataforma.

2. Entidades globais devem ser explicitamente identificadas e documentadas.

3. Toda consulta empresarial deve respeitar a empresa do usuário autenticado.

4. O `company_id` utilizado em operações deve ser obtido exclusivamente do contexto autenticado.

5. Nunca confiar em `company_id` enviado pelo:

   * frontend;
   * corpo da requisição;
   * query string;
   * cabeçalho personalizado;
   * parâmetro de rota.

6. Mesmo quando o frontend enviar `company_id`, o backend deve ignorá-lo ou validar rigorosamente contra o contexto autenticado.

7. Toda operação de leitura deve filtrar por `company_id`.

8. Toda operação de atualização deve utilizar simultaneamente:

   * identificador do registro;
   * `company_id` autenticado.

9. Toda operação de exclusão deve utilizar simultaneamente:

   * identificador do registro;
   * `company_id` autenticado.

10. Toda criação deve preencher o `company_id` no backend.

11. Não utilizar buscas empresariais apenas pelo `id`.

Exemplo proibido:

```typescript
repository.findById(id);
```

Exemplo esperado:

```typescript
repository.findByIdAndCompanyId(id, authenticatedCompanyId);
```

12. Relacionamentos entre entidades devem ser validados para garantir que pertencem à mesma empresa.

13. Um registro de uma empresa nunca poderá ser associado a um registro de outra empresa.

14. Exportações, relatórios, dashboards, notificações, arquivos e pesquisas também devem respeitar o isolamento multiempresa.

15. Jobs em segundo plano devem carregar e validar explicitamente o contexto da empresa.

16. Cache deve utilizar `company_id` na composição da chave.

17. Eventos e filas devem carregar o identificador da empresa.

18. Logs empresariais devem registrar o contexto da empresa sem expor dados sensíveis.

19. Criar testes obrigatórios demonstrando que um usuário da empresa A não consegue:

* visualizar;
* atualizar;
* excluir;
* exportar;
* vincular;
* pesquisar;
* acessar arquivos da empresa B.

20. Falhas de isolamento multiempresa devem ser tratadas como vulnerabilidades críticas.

---

# 6. Autenticação e autorização

1. Autenticação e autorização são responsabilidades diferentes.

2. Um usuário autenticado não deve receber acesso automático a todas as funcionalidades.

3. Toda operação protegida deve validar:

   * identidade do usuário;
   * empresa ativa;
   * vínculo com a empresa;
   * status do vínculo;
   * perfil;
   * permissões;
   * escopo do recurso;
   * feature habilitada.

4. Permissões devem ser verificadas no backend.

5. Ocultar um botão no frontend não representa segurança.

6. O frontend pode ocultar ou desabilitar ações para melhorar a experiência, mas o backend deve sempre realizar nova validação.

7. Utilizar permissões granulares, como:

   * `appointments.read`;
   * `appointments.create`;
   * `appointments.update`;
   * `appointments.cancel`;
   * `patients.read`;
   * `medical_records.read`;
   * `medical_records.write`;
   * `financial.read`;
   * `financial.manage`;
   * `company.settings.manage`.

8. Evitar condições rígidas como:

```typescript
if (user.role === "admin")
```

9. Preferir verificações por capacidade:

```typescript
authorization.can(user, "appointments.update", appointment);
```

10. Alterações de perfil e permissão devem gerar auditoria.

11. O sistema deve impedir elevação indevida de privilégios.

12. Um usuário não pode conceder permissões superiores às que possui, salvo regra administrativa explicitamente autorizada.

13. O usuário deve ter apenas as permissões necessárias para sua função.

14. Aplicar o princípio do menor privilégio.

15. Recursos sensíveis devem exigir autorização contextual, não apenas permissão genérica.

---

# 7. Segmentos, módulos e configurações

1. Não criar condições fixas por segmento espalhadas pela interface ou pelo backend.

Exemplo proibido:

```typescript
if (segment === "barbershop") {
  // comportamento específico
}
```

2. Diferenças entre segmentos devem ser resolvidas por:

   * feature flags;
   * configurações;
   * capacidades;
   * módulos habilitados;
   * metadados;
   * templates;
   * políticas configuráveis.

3. O segmento deve fornecer uma configuração inicial, não criar uma limitação permanente.

4. Empresas devem poder personalizar recursos independentemente do segmento original, conforme o plano contratado.

5. Deve existir uma camada de configuração resolvida que combine:

   * padrões globais;
   * configuração do segmento;
   * plano contratado;
   * módulos adicionais;
   * configuração da empresa;
   * permissões do usuário.

6. A prioridade das configurações deve ser documentada.

7. A interface deve consumir configurações resolvidas, sem duplicar lógica de resolução.

8. Feature flags devem possuir:

   * nome estável;
   * descrição;
   * valor padrão;
   * escopo;
   * data de criação;
   * responsável;
   * estratégia de remoção, quando temporárias.

9. Não utilizar feature flags permanentes para esconder código abandonado.

10. Alterações em configurações sensíveis devem gerar auditoria.

---

# 8. Banco de dados e migrations

1. Nunca alterar migrations antigas já aplicadas.

2. Toda alteração estrutural deve gerar uma nova migration.

3. Migrations devem ser:

   * determinísticas;
   * revisáveis;
   * seguras;
   * compatíveis com os dados existentes.

4. Não realizar operações destrutivas sem:

   * plano de migração;
   * backup;
   * análise de impacto;
   * autorização explícita.

5. Campos obrigatórios adicionados a tabelas existentes devem considerar os registros anteriores.

6. Migrations com transformação de dados devem ser testadas.

7. Criar índices para consultas frequentes.

8. Índices empresariais devem normalmente começar ou incluir `company_id`.

9. Criar constraints para garantir integridade sempre que possível.

10. Não depender apenas de validações da aplicação para proteger integridade crítica.

11. Chaves estrangeiras devem ser utilizadas quando adequadas.

12. Exclusões em cascata devem ser avaliadas cuidadosamente.

13. Dados financeiros, clínicos e de auditoria não devem ser removidos silenciosamente.

14. Quando necessário, utilizar:

* exclusão lógica;
* cancelamento;
* inativação;
* versionamento;
* estorno.

15. Datas devem possuir convenção única e documentada.

16. Armazenar timestamps preferencialmente em UTC.

17. Conversões para o fuso da empresa devem acontecer nas bordas da aplicação.

18. Valores monetários não devem usar ponto flutuante impreciso.

19. Valores monetários devem utilizar:

* inteiros em centavos; ou
* tipo decimal adequado.

20. Dados clínicos e financeiros devem possuir regras específicas de retenção e integridade.

---

# 9. Segurança

1. Nunca colocar credenciais no código.

2. Todas as variáveis sensíveis devem estar em variáveis de ambiente ou cofre de segredos.

3. O arquivo `.env` real nunca deve ser versionado.

4. Manter um `.env.example` sem valores secretos.

5. Não registrar em logs:

   * senhas;
   * tokens;
   * cookies;
   * prontuários;
   * dados completos de pagamento;
   * documentos pessoais completos;
   * segredos;
   * credenciais.

6. Validar toda entrada no backend.

7. Não confiar em validações realizadas apenas no frontend.

8. Rejeitar campos desconhecidos quando isso aumentar a segurança do contrato.

9. Aplicar proteção contra:

   * injeção;
   * XSS;
   * CSRF, quando aplicável;
   * acesso horizontal indevido;
   * acesso vertical indevido;
   * upload malicioso;
   * força bruta;
   * enumeração de recursos;
   * vazamento de informações em erros;
   * mass assignment.

10. Não retornar stack trace para o usuário final.

11. Mensagens externas devem ser seguras e compreensíveis.

12. Informações técnicas detalhadas devem ficar apenas em logs internos protegidos.

13. Aplicar rate limiting em pontos sensíveis.

14. Uploads devem validar:

* tamanho;
* tipo real do arquivo;
* extensão;
* assinatura;
* nome;
* autorização;
* destino;
* possibilidade de execução.

15. Arquivos privados devem utilizar URLs protegidas ou temporárias.

16. Tokens devem possuir:

* expiração;
* finalidade;
* escopo;
* possibilidade de revogação, quando aplicável.

17. Dependências devem ser revisadas quanto a vulnerabilidades conhecidas.

18. Segredos diferentes devem ser utilizados por ambiente.

19. Ambientes de desenvolvimento, homologação e produção devem ser isolados.

20. Dados reais de clientes não devem ser copiados para desenvolvimento sem anonimização e autorização.

---

# 10. Dados clínicos e privacidade

1. Prontuários clínicos são dados altamente sensíveis.

2. Nunca expor prontuário clínico à recepção sem permissão explícita e necessidade operacional comprovada.

3. Permissões de prontuário devem ser separadas de permissões gerais de pacientes.

4. Visualizar cadastro do paciente não significa poder visualizar seu prontuário.

5. A recepção pode receber apenas informações necessárias para sua função, como:

   * nome;
   * contato;
   * horário;
   * profissional;
   * status do atendimento;
   * observações administrativas autorizadas.

6. Informações clínicas devem ser acessíveis somente por profissionais autorizados.

7. Todo acesso a prontuário deve gerar auditoria contendo:

   * usuário;
   * empresa;
   * paciente;
   * ação;
   * data e hora;
   * origem;
   * contexto permitido.

8. Alterações em prontuário devem manter rastreabilidade.

9. Não sobrescrever silenciosamente informações clínicas relevantes.

10. Correções clínicas devem preservar histórico, autor e data.

11. Exportações de dados clínicos devem exigir autorização específica.

12. Notificações não devem expor informações clínicas sensíveis.

13. Logs técnicos não devem conter conteúdo de prontuário.

14. Dados sensíveis devem ser protegidos em trânsito e em repouso, conforme a arquitetura adotada.

15. A implementação deve considerar os princípios da LGPD:

* finalidade;
* necessidade;
* adequação;
* segurança;
* prevenção;
* transparência;
* responsabilização;
* livre acesso;
* qualidade dos dados;
* não discriminação.

---

# 11. Auditoria

1. Operações financeiras e clínicas devem gerar auditoria obrigatória.

2. Também devem gerar auditoria:

   * alterações de permissões;
   * alterações de plano;
   * alterações de configurações sensíveis;
   * acesso a prontuário;
   * exportações;
   * cancelamentos;
   * estornos;
   * exclusões;
   * mudanças de status críticas;
   * login administrativo;
   * tentativas de acesso negadas relevantes.

3. Uma auditoria deve registrar, conforme aplicável:

   * `company_id`;
   * usuário;
   * ação;
   * entidade;
   * identificador da entidade;
   * data e hora;
   * valores anteriores;
   * valores posteriores;
   * motivo;
   * endereço de origem;
   * dispositivo ou agente;
   * correlação da requisição.

4. Registros de auditoria não devem ser alterados pela aplicação comum.

5. Registros de auditoria não devem ser apagados silenciosamente.

6. Dados sensíveis devem ser mascarados na auditoria quando o conteúdo completo não for necessário.

7. Auditoria deve ser consultável apenas por usuários autorizados.

8. A ausência de auditoria em uma operação obrigatória deve impedir a conclusão da funcionalidade.

---

# 12. Integrações externas

1. Toda integração externa deve possuir um contrato interno.

2. Cada fornecedor deve possuir um adaptador próprio.

3. Casos de uso não devem conhecer detalhes específicos do fornecedor.

4. WhatsApp, pagamentos, e-mail, armazenamento e assinatura digital devem ser acessados por interfaces abstratas.

Exemplo:

```typescript
interface MessagingGateway {
  sendMessage(input: SendMessageInput): Promise<SendMessageResult>;
}
```

5. Não acoplar regras de negócio diretamente a:

   * Meta;
   * Stripe;
   * Mercado Pago;
   * Asaas;
   * Twilio;
   * Cloudinary;
   * Amazon S3;
   * qualquer fornecedor específico.

6. Integrações devem possuir:

   * timeout;
   * retry controlado;
   * idempotência;
   * tratamento de falhas;
   * logs;
   * métricas;
   * circuit breaker, quando necessário;
   * fallback, quando aplicável.

7. Não repetir operações financeiras automaticamente sem garantir idempotência.

8. Webhooks devem validar:

   * assinatura;
   * origem;
   * evento;
   * idempotência;
   * vínculo com a empresa;
   * ordem dos eventos.

9. Webhooks duplicados não podem causar efeitos duplicados.

10. Eventos fora de ordem devem ser tratados adequadamente.

11. Falha em uma integração não deve corromper o estado interno.

12. Operações externas críticas devem possuir estado rastreável, como:

* pendente;
* processando;
* concluída;
* falhou;
* cancelada.

13. Credenciais de integrações devem ser segregadas por ambiente e, quando necessário, por empresa.

14. O sistema deve permitir substituir o fornecedor sem reescrever as regras centrais de negócio.

---

# 13. Operações financeiras

1. Toda operação financeira deve ser idempotente.

2. Valores financeiros devem ser calculados e validados no backend.

3. Nunca confiar em valores enviados pelo frontend.

4. O backend deve determinar:

   * preço;
   * desconto permitido;
   * multa;
   * juros;
   * total;
   * saldo;
   * status.

5. Toda alteração financeira relevante deve gerar auditoria.

6. Pagamentos não devem ser considerados concluídos apenas por redirecionamento do frontend.

7. A confirmação deve ocorrer por resposta confiável do gateway ou webhook validado.

8. Estornos e cancelamentos devem manter histórico.

9. Não excluir transações financeiras concluídas.

10. Utilizar lançamentos compensatórios ou estornos quando necessário.

11. Conciliação financeira deve considerar duplicidade, atraso e eventos fora de ordem.

12. Operações críticas devem possuir identificador de idempotência.

13. Relatórios devem deixar claro:

* competência;
* caixa;
* recebido;
* pendente;
* cancelado;
* estornado.

14. Permissões financeiras devem ser independentes das permissões operacionais.

---

# 14. Agenda e disponibilidade

1. O backend deve ser a fonte oficial da disponibilidade.

2. O frontend nunca deve confirmar sozinho que um horário está disponível.

3. A criação do agendamento deve verificar novamente:

   * empresa;
   * profissional;
   * serviço;
   * unidade;
   * duração;
   * intervalo;
   * bloqueios;
   * agenda;
   * capacidade;
   * conflitos;
   * fuso horário.

4. A verificação e a reserva devem ocorrer de forma transacional ou atomicamente segura.

5. Duas pessoas não podem reservar o mesmo recurso no mesmo horário por condição de corrida.

6. Alterações de duração devem recalcular conflitos.

7. Cancelamentos, reagendamentos e encaixes devem possuir regras configuráveis.

8. Não utilizar regras rígidas por segmento.

9. Recursos agendáveis devem ser configuráveis, por exemplo:

   * profissional;
   * sala;
   * cadeira;
   * equipamento;
   * veículo;
   * mesa;
   * pet;
   * unidade.

10. O sistema deve permitir múltiplos fusos horários quando necessário.

11. Lembretes devem ser derivados de políticas configuráveis.

12. Falhas no envio de lembretes não devem cancelar o agendamento.

13. Reenvios devem evitar mensagens duplicadas.

14. Todas as mudanças relevantes de status devem ser rastreáveis.

---

# 15. TypeScript e qualidade de código

1. Utilizar TypeScript com modo estrito.

2. Não utilizar `any` sem justificativa técnica documentada.

3. Preferir:

   * tipos explícitos;
   * generics;
   * unions;
   * unknown com narrowing;
   * schemas de validação.

4. Não realizar casts apenas para silenciar o compilador.

5. Não utilizar `as` para ignorar incompatibilidades reais.

6. Contratos de entrada e saída devem ser tipados.

7. Tipos de domínio não devem depender de tipos do framework.

8. Evitar duplicação de tipos incompatíveis entre frontend e backend.

9. Compartilhar contratos somente quando isso não criar acoplamento inadequado.

10. Funções devem possuir responsabilidade clara.

11. Evitar funções excessivamente longas.

12. Evitar componentes com múltiplas responsabilidades.

13. Nomes devem representar intenção, não apenas implementação.

14. Não manter código morto.

15. Não manter comentários que contradigam o código.

16. Comentários devem explicar decisões, não repetir o que o código já diz.

17. Erros devem ser tipados ou classificados.

18. Não capturar erros silenciosamente.

19. Não utilizar `console.log` como mecanismo permanente de observabilidade.

20. Lint, formatter e verificação de tipos devem fazer parte da validação obrigatória.

---

# 16. Testes

1. Toda implementação deve criar ou atualizar testes.

2. Nenhuma correção de bug deve ser concluída sem um teste que reproduza o problema.

3. Os testes devem cobrir:

   * caminho feliz;
   * entradas inválidas;
   * ausência de autenticação;
   * ausência de permissão;
   * empresa incorreta;
   * recurso inexistente;
   * conflito;
   * integração indisponível;
   * duplicidade;
   * condições de corrida, quando relevantes.

4. Testes não devem depender desnecessariamente de ordem de execução.

5. Testes devem ser determinísticos.

6. Não utilizar sleeps arbitrários para corrigir testes instáveis.

7. Não remover testes para fazer a pipeline passar.

8. Não enfraquecer uma asserção sem justificar a mudança.

9. Testes de isolamento multiempresa são obrigatórios para entidades empresariais.

10. Testes de autorização são obrigatórios para rotas protegidas.

11. Testes de regressão são obrigatórios para bugs corrigidos.

12. Integrações externas devem ser testadas por adaptadores ou contratos.

13. Mockar apenas as fronteiras externas necessárias.

14. Não mockar toda a lógica a ponto de o teste não validar comportamento real.

15. Fluxos críticos devem possuir testes de integração.

16. Fluxos principais do usuário devem possuir testes ponta a ponta quando viável.

17. A cobertura não deve ser usada isoladamente como medida de qualidade.

18. Priorizar cobertura de regras críticas, riscos e comportamentos.

19. Uma funcionalidade não está pronta se os testes:

* falham;
* estão ignorados;
* estão instáveis;
* não cobrem a regra principal.

---

# 17. Frontend e experiência do usuário

1. Criar componentes responsivos.

2. Testar obrigatoriamente:

   * celular;
   * tablet;
   * notebook;
   * desktop.

3. Não construir telas apenas para uma resolução específica.

4. A interface deve suportar:

   * textos maiores;
   * diferentes quantidades de dados;
   * estados vazios;
   * carregamento;
   * falhas;
   * lentidão;
   * permissões limitadas.

5. Toda ação assíncrona deve apresentar feedback.

6. Evitar cliques duplicados em ações críticas.

7. Botões de ações em andamento devem ser protegidos contra repetição indevida.

8. Formulários devem:

   * indicar campos obrigatórios;
   * preservar dados quando possível;
   * mostrar erros próximos ao campo;
   * explicar como corrigir o problema.

9. Não exibir mensagens técnicas ao usuário final.

10. Não esconder erros importantes.

11. Componentes devem ser acessíveis por teclado.

12. Campos devem possuir labels adequadas.

13. Modais devem controlar foco corretamente.

14. Contraste e legibilidade devem ser validados.

15. Não depender exclusivamente de cor para transmitir significado.

16. A interface deve respeitar permissões e configurações resolvidas.

17. Não duplicar no frontend regras sensíveis que pertencem ao backend.

18. Datas, moedas e números devem respeitar localização e fuso configurados.

19. Tabelas devem ser adaptadas para telas menores.

20. Interfaces complexas devem possuir alternativas adequadas para celular, em vez de apenas reduzir o tamanho.

---

# 18. Acessibilidade

1. Buscar conformidade com WCAG 2.2, no mínimo nível AA para os fluxos principais.

2. Utilizar HTML semântico.

3. Garantir navegação por teclado.

4. Garantir foco visível.

5. Ícones interativos devem possuir nome acessível.

6. Imagens relevantes devem possuir texto alternativo.

7. Imagens decorativas devem ser ignoradas por leitores de tela.

8. Mensagens de erro devem ser anunciáveis por tecnologias assistivas.

9. Não utilizar placeholders como substitutos de labels.

10. Componentes personalizados devem preservar comportamento acessível equivalente aos elementos nativos.

---

# 19. Performance e escalabilidade

1. Não realizar otimizações prematuras sem medição.

2. Não ignorar problemas evidentes de escalabilidade.

3. Evitar consultas N+1.

4. Paginar listagens potencialmente grandes.

5. Não carregar todos os registros de uma empresa sem necessidade.

6. Exportações grandes devem ser processadas de maneira segura e controlada.

7. Jobs demorados não devem bloquear requisições síncronas.

8. Cache deve:

   * considerar empresa;
   * possuir expiração;
   * possuir estratégia de invalidação;
   * não vazar dados entre usuários.

9. Métricas devem acompanhar operações críticas.

10. Consultas lentas devem ser identificáveis.

11. Arquivos e imagens devem ser entregues de forma otimizada.

12. A interface deve evitar requisições duplicadas desnecessárias.

13. Implementar busca, filtros e paginação no backend quando o volume justificar.

14. Definir limites para:

* uploads;
* paginação;
* exportações;
* relatórios;
* requisições;
* processamento.

---

# 20. Observabilidade

1. Toda requisição deve possuir identificador de correlação quando viável.

2. Logs devem ser estruturados.

3. Logs devem registrar contexto suficiente para investigação, sem expor dados sensíveis.

4. Erros inesperados devem ser monitorados.

5. Integrações devem possuir métricas de:

   * sucesso;
   * falha;
   * latência;
   * timeout;
   * retry.

6. Jobs devem possuir rastreabilidade.

7. Falhas silenciosas são proibidas.

8. Operações críticas devem produzir eventos ou registros que permitam diagnóstico.

9. Alertas devem priorizar problemas que afetam:

   * segurança;
   * pagamentos;
   * agenda;
   * prontuários;
   * autenticação;
   * isolamento multiempresa.

10. Logs técnicos e auditoria de negócio devem ser tratados como conceitos separados.

---

# 21. Concorrência, consistência e idempotência

1. Operações críticas devem considerar acessos simultâneos.

2. Não utilizar apenas uma verificação seguida de escrita quando houver risco de condição de corrida.

3. Utilizar transações, locks, constraints ou mecanismos equivalentes quando necessário.

4. Criação de agendamentos deve impedir dupla reserva.

5. Processamento financeiro deve impedir cobrança duplicada.

6. Webhooks devem impedir processamento duplicado.

7. Jobs reexecutados não devem gerar efeitos duplicados.

8. Operações idempotentes devem possuir chaves estáveis.

9. Mudanças de estado devem validar transições permitidas.

10. Não permitir estados impossíveis por chamadas fora de ordem.

---

# 22. Estados e regras de domínio

1. Status não devem ser strings livres espalhadas pelo sistema.

2. Utilizar tipos, enums ou objetos de valor apropriados.

3. Toda transição de estado deve possuir regra explícita.

4. Exemplo: um agendamento cancelado não pode ser concluído sem uma transição autorizada.

5. O backend deve rejeitar transições inválidas.

6. A interface deve refletir as ações permitidas, mas não ser a responsável pela segurança.

7. Mudanças de estado críticas devem gerar auditoria.

8. As regras de transição devem possuir testes.

---

# 23. APIs e contratos

1. Endpoints devem possuir contratos claros.

2. Entradas devem ser validadas.

3. Respostas devem possuir formato consistente.

4. Erros devem possuir:

   * código estável;
   * mensagem compreensível;
   * status adequado;
   * identificador de correlação quando útil.

5. Não expor modelos internos do banco diretamente como contrato público.

6. Não aceitar atualização massiva irrestrita de entidades.

7. Utilizar DTOs ou contratos específicos para cada operação.

8. APIs devem ser versionadas quando mudanças incompatíveis forem necessárias.

9. Mudanças em contratos devem considerar consumidores existentes.

10. Documentar endpoints e exemplos relevantes.

11. Dados sensíveis não devem aparecer por padrão nas respostas.

12. Retornar apenas os campos necessários.

---

# 24. Documentação

1. Toda funcionalidade deve atualizar a documentação correspondente.

2. A documentação deve incluir:

   * objetivo;
   * regra de negócio;
   * permissões;
   * entidades;
   * endpoints;
   * configurações;
   * feature flags;
   * migrations;
   * testes;
   * limitações;
   * decisões arquiteturais relevantes.

3. Variáveis de ambiente devem ser documentadas sem expor valores reais.

4. Integrações devem documentar:

   * contrato;
   * autenticação;
   * webhooks;
   * retries;
   * idempotência;
   * estados de erro.

5. Decisões arquiteturais importantes devem possuir ADR ou registro equivalente.

6. A documentação deve ser atualizada na mesma fase da implementação.

7. Não deixar a documentação para uma etapa futura indefinida.

---

# 25. Dependências e bibliotecas

1. Não adicionar dependências sem avaliar:

   * necessidade;
   * manutenção;
   * licença;
   * segurança;
   * tamanho;
   * compatibilidade;
   * alternativas já existentes no projeto.

2. Não instalar bibliotecas para resolver problemas simples que podem ser resolvidos com recursos já disponíveis.

3. Não duplicar bibliotecas com a mesma finalidade sem justificativa.

4. Dependências devem possuir versões controladas.

5. Atualizações importantes devem ser testadas antes de entrar em produção.

6. Não utilizar bibliotecas abandonadas em partes críticas.

---

# 26. Git e revisão

1. Cada alteração deve possuir escopo compreensível.

2. Commits devem representar mudanças coerentes.

3. Não misturar correções não relacionadas no mesmo commit.

4. Não versionar:

   * credenciais;
   * arquivos `.env`;
   * dumps com dados reais;
   * arquivos temporários;
   * logs;
   * artefatos desnecessários.

5. Mudanças em segurança, permissões, banco, finanças e prontuários exigem revisão cuidadosa.

6. Antes de concluir uma fase, revisar o diff completo.

7. Verificar se arquivos foram alterados ou removidos acidentalmente.

8. Não utilizar force push em branches compartilhadas sem autorização.

---

# 27. Ambientes e implantação

1. Manter ambientes separados para:

   * desenvolvimento;
   * testes;
   * homologação;
   * produção.

2. Configurações específicas do ambiente devem ficar fora do código.

3. Toda implantação deve permitir identificar:

   * versão;
   * commit;
   * data;
   * responsável;
   * migrations executadas.

4. Migrations devem ser executadas de forma controlada.

5. Uma implantação não deve depender de alterações manuais não documentadas.

6. Implementar verificações de saúde da aplicação.

7. Ter estratégia de rollback para mudanças críticas.

8. Mudanças incompatíveis devem utilizar estratégia de implantação gradual quando necessário.

9. Não remover imediatamente colunas ou contratos ainda utilizados por versões anteriores.

10. Preferir mudanças compatíveis em etapas:

    * adicionar;
    * migrar;
    * trocar consumo;
    * validar;
    * remover posteriormente.

---

# 28. Compatibilidade e evolução

1. Evitar quebrar funcionalidades existentes.

2. Alterações em comportamento existente devem possuir testes de regressão.

3. Mudanças incompatíveis devem ser explicitamente planejadas.

4. Não alterar contratos públicos silenciosamente.

5. Não alterar significado de campos existentes sem migration e documentação.

6. Funcionalidades antigas devem ser descontinuadas de maneira planejada.

7. Código legado deve ser tratado com testes antes de refatorações relevantes.

---

# 29. Regras específicas para agentes de IA

1. O agente deve ler estas regras antes de implementar qualquer fase.

2. O agente não pode assumir que possui autorização para:

   * apagar arquivos;
   * alterar migrations antigas;
   * reestruturar toda a aplicação;
   * trocar tecnologias;
   * alterar contratos existentes;
   * modificar funcionalidades fora do escopo.

3. Antes de editar, o agente deve inspecionar a estrutura atual do projeto.

4. O agente deve reutilizar padrões já estabelecidos quando forem seguros e adequados.

5. O agente não deve inventar arquivos, endpoints, tabelas ou APIs sem verificar o projeto.

6. O agente deve informar claramente:

   * o que foi alterado;
   * quais arquivos foram alterados;
   * quais migrations foram criadas;
   * quais testes foram criados;
   * quais testes foram executados;
   * quais verificações manuais foram realizadas;
   * quais limitações permanecem.

7. O agente não pode afirmar que testou algo que não executou.

8. O agente não pode afirmar que verificou no navegador se não realizou essa verificação.

9. Quando não puder realizar uma etapa, deve informar explicitamente.

10. O agente deve parar ao concluir a fase solicitada.

11. O agente não deve começar automaticamente a próxima fase.

12. O agente deve corrigir falhas encontradas dentro do escopo antes de considerar a fase concluída.

---

# 30. Checklist obrigatório antes da conclusão

Antes de concluir qualquer fase, confirmar:

## Escopo

* [ ] Foi implementada apenas a fase solicitada.
* [ ] Nenhuma funcionalidade futura foi antecipada.
* [ ] Nenhum arquivo foi apagado sem autorização.
* [ ] Não houve refatoração desnecessária fora do escopo.

## Segurança

* [ ] Nenhuma credencial foi incluída no código.
* [ ] Entradas foram validadas no backend.
* [ ] Permissões foram validadas no backend.
* [ ] Não há exposição indevida de dados sensíveis.
* [ ] Logs não contêm informações protegidas.

## Multiempresa

* [ ] Entidades empresariais possuem `company_id`.
* [ ] O `company_id` vem do usuário autenticado.
* [ ] Consultas filtram pela empresa.
* [ ] Atualizações e exclusões filtram pela empresa.
* [ ] Relacionamentos pertencem à mesma empresa.
* [ ] Existem testes de isolamento entre empresas.

## Banco de dados

* [ ] Nenhuma migration antiga foi alterada.
* [ ] Uma nova migration foi criada, quando necessária.
* [ ] Constraints e índices foram avaliados.
* [ ] A migration foi testada.
* [ ] Não existe perda silenciosa de dados.

## Backend

* [ ] Regras de negócio estão fora dos controllers.
* [ ] Permissões foram aplicadas.
* [ ] Erros foram tratados.
* [ ] Operações críticas consideram concorrência.
* [ ] Operações repetíveis possuem idempotência.

## Frontend

* [ ] A interface utiliza configurações resolvidas.
* [ ] Não existem condições rígidas por segmento.
* [ ] Estados de loading, vazio e erro foram implementados.
* [ ] A interface foi testada em celular.
* [ ] A interface foi testada em tablet.
* [ ] A interface foi testada em desktop.
* [ ] Acessibilidade básica foi validada.

## Integrações

* [ ] A integração utiliza um adaptador.
* [ ] Não existe chamada direta dentro das regras de negócio.
* [ ] Timeout e falhas foram tratados.
* [ ] Idempotência foi considerada.
* [ ] Webhooks validam autenticidade e duplicidade.

## Dados sensíveis

* [ ] A recepção não acessa prontuário sem permissão explícita.
* [ ] Acesso clínico gera auditoria.
* [ ] Operações financeiras geram auditoria.
* [ ] Exportações sensíveis exigem permissão específica.

## Qualidade

* [ ] Testes foram criados ou atualizados.
* [ ] Testes unitários passaram.
* [ ] Testes de integração passaram.
* [ ] Testes de autorização passaram.
* [ ] Testes multiempresa passaram.
* [ ] Verificação de tipos passou.
* [ ] Lint passou.
* [ ] Não foram ignorados testes para liberar a entrega.

## Documentação e validação

* [ ] A documentação foi atualizada.
* [ ] Variáveis de ambiente foram documentadas.
* [ ] A funcionalidade foi verificada no navegador.
* [ ] Os fluxos principais foram executados manualmente.
* [ ] Limitações conhecidas foram registradas.
* [ ] O diff final foi revisado.

---

# 31. Regra final

Quando houver conflito entre velocidade de entrega e:

* segurança;
* privacidade;
* isolamento multiempresa;
* integridade financeira;
* integridade clínica;
* autorização;
* consistência dos dados;

a segurança, a privacidade e a integridade devem prevalecer.

Nenhuma funcionalidade deve ser aprovada quando existir risco conhecido de:

* vazamento entre empresas;
* acesso indevido a prontuários;
* cobrança duplicada;
* perda de dados;
* elevação de privilégios;
* inconsistência financeira;
* exposição de credenciais;
* operação crítica sem auditoria.

A plataforma deve ser construída para permanecer segura, configurável, auditável, escalável e sustentável mesmo com o crescimento do número de empresas, segmentos, usuários, unidades, profissionais e integrações.
