# ADR 0003 - Resolução Dinâmica de Configurações por Segmento

## Status
Aprovado

## Contexto
O MVP da Agenda Inteligente focará em barbearias, mas o sistema deve ser estruturado para suportar segmentos clínicos como psicologia e nutrição logo em seguida. Múltiplos segmentos possuem diferentes terminologias (ex: "Barbeiro", "Terapeuta", "Nutricionista") e regras de comportamento (ex: prontuários para saúde). Precisamos evitar o acoplamento rígido de regras de negócios com condicionais estáticas de strings (`if segment == 'barbershop'`), o que degradaria rapidamente a manutenibilidade do código.

## Decisão
Implementaremos um motor de **Resolução Dinâmica de Configurações (`ConfigurationResolver`)**. Os segmentos da plataforma serão presets de metadados, definindo labels de tradução (ex: qual termo usar para "profissional", "cliente", "agenda"), recursos ativos (feature flags) e configurações de políticas permitidas. O backend gerará e cacheará uma configuração única resolvida para a empresa com base na prioridade: (1) padrões globais -> (2) segmento -> (3) plano -> (4) módulos adicionais -> (5) customizações da empresa. O frontend consumirá essa configuração em tempo de execução para se auto-adaptar.

## Alternativas Consideradas
* **Condicionais Estáticas Hardcoded (`if segment`):** Rejeitado por violar a Constituição Técnica, espalhar complexidade pelo código e impedir a escalabilidade de novos segmentos de forma rápida.
* **Repositórios e Deploy Isolados por Segmento:** Rejeitado pois destruiria o modelo de negócios SaaS unificado, gerando código duplicado e alto custo de manutenção de múltiplos softwares.

## Consequências Positivas
* **Código Único e Limpo:** A lógica do backend e do frontend permanece limpa de desvios condicionais por segmento físico.
* **Fácil Expansão de Segmentos:** A inclusão de novos segmentos como "Dentistas" ou "Pet shops" torna-se uma tarefa de configuração e adição de novos presets de metadados no banco, sem a necessidade de reescrever fluxos centrais.
* **Flexibilidade Total:** Permite que empresas personalizem regras dentro do seu segmento sem quebrar o padrão do software.

## Consequências Negativas
* **Maior Complexidade Inicial:** Exige a modelagem inicial de uma estrutura robusta de chaves, valores de metadados e DTOs no backend e frontend.
* **Overhead de Processamento:** A fusão de múltiplas camadas de configuração pode adicionar milissegundos nas requisições.

## Riscos
* Risco de latência no carregamento dinâmico das configurações da empresa nas chamadas da API. Mitigado pela implementação de cache em memória (Redis) das configurações resolvidas da empresa, com invalidação automática quando houver atualizações cadastrais.

## Condições para Revisão Futura
Esta decisão deverá ser reavaliada se:
1. Surgirem fluxos operacionais ou telas de segmentos futuros que sejam tão radicalmente diferentes (ex: um painel de monitoramento hospitalar em tempo real) que a abstração de metadados e campos dinâmicos não seja suficiente para acomodar as diferenças de interface de forma elegante.
