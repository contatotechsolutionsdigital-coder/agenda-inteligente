# ADR 0002 - Estratégia de Isolamento Multiempresa com Banco de Dados Compartilhado

## Status
Aprovado

## Contexto
Como uma plataforma SaaS multiempresa, a Agenda Inteligente precisa hospedar centenas de clientes (empresas) independentes. É necessário escolher um modelo de arquitetura de banco de dados que garanta isolamento de dados absoluto (impedindo que a empresa A visualize os dados da empresa B), mantendo o custo de infraestrutura baixo e simplificando o processo de migração de esquemas de banco de dados.

## Decisão
Implementaremos a estratégia de **Banco de Dados Compartilhado com Esquema Compartilhado (Shared Database, Shared Schema)**. Todas as tabelas que possuem escopo empresarial conterão obrigatoriamente a coluna `company_id`. O isolamento será garantido logicamente no backend, onde o middleware de inquilino (Tenant) injetará o `company_id` resolvido do token de autenticação diretamente no contexto de todas as consultas e operações de escrita, rejeitando dados enviados pelo frontend ou via parâmetros abertos.

## Alternativas Consideradas
* **Banco de Dados Isolado por Empresa (Single Tenant DB):** Rejeitado devido ao altíssimo custo financeiro de infraestrutura e complexidade operacional para gerenciar conexões dinâmicas e backups de múltiplos bancos separados.
* **Esquemas Separados por Empresa (Schema-per-Tenant no mesmo banco):** Rejeitado porque o overhead de conexões de múltiplos esquemas e a execução lenta de migrações globais dificultariam a escalabilidade do MVP.

## Consequências Positivas
* **Custo Mínimo de Infraestrutura:** Uso de um único cluster de banco de dados PostgreSQL dimensionado eficientemente para todas as empresas.
* **Simplicidade de Migração:** Alterações de esquema ocorrem de uma só vez para todas as empresas por meio de migrations padrões do Django.
* **Simplicidade de Desenvolvimento:** Não há necessidade de alternar dinamicamente strings de conexão de banco de dados por requisição.

## Consequências Negativas
* **Risco de Vazamento de Dados:** Como todas as empresas residem no mesmo banco e tabelas físicas, um erro de programação ou a falta do filtro de `company_id` em uma consulta exporia dados confidenciais a terceiros.
* **Efeito "Vizinho Barulhento":** Uma empresa com uso massivo e ineficiente de consultas pode degradar a performance do banco de dados compartilhado, afetando outras empresas hospedadas na mesma instância.

## Riscos
* Risco de falha de atenção do desenvolvedor ao esquecer de adicionar cláusulas de filtragem de empresa em consultas complexas ou raw queries. Mitigado por meio de:
  1. Uso de Querysets customizados e middlewares que forçam a injeção do filtro de `company_id`.
  2. Escrita obrigatória de testes automatizados de isolamento de tenant para cada nova entidade, validando que a empresa A não consegue acessar recursos da empresa B.

## Condições para Revisão Futura
Esta decisão deverá ser reavaliada se:
1. Requisitos de conformidade legal de grandes corporações exigirem contratualmente o armazenamento físico de dados em bancos de dados ou servidores dedicados.
2. A base de dados centralizada atingir limites de escalabilidade vertical de hardware que justifiquem a migração para estratégias de Sharding (distribuição física por regiões ou ID de empresa).
