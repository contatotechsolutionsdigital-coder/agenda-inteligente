# ADR 0001 - Adoção de Monólito Modular para o MVP da Agenda Inteligente

## Status
Aprovado

## Contexto
A Agenda Inteligente é uma plataforma SaaS multiempresa de agendamento em fase de desenvolvimento inicial (MVP). Precisamos definir a arquitetura de código e implantação para balancear a velocidade de entrega, facilidade de manutenção por poucos desenvolvedores, custos operacionais iniciais e a viabilidade de escalar o sistema no futuro conforme a base de clientes crescer.

## Decisão
Adotaremos uma arquitetura de **Monólito Modular** para o backend da aplicação. O projeto será estruturado em um único repositório de código, porém fisicamente organizado em módulos/aplicativos Django independentes e altamente coesos (como `companies`, `users`, `schedules`, `appointments`, `notifications` e `audit`). A comunicação entre os módulos será restrita a chamadas de interfaces ou serviços bem definidos, evitando acoplamento direto ou consultas cruzadas diretas de banco de dados fora do escopo do módulo.

## Alternativas Consideradas
* **Microserviços:** Rejeitado nesta fase devido ao alto custo operacional inicial de infraestrutura, complexidade no gerenciamento de transações distribuídas (Sagas), latência de rede e overhead de deploy.
* **Monólito Tradicional Acoplado (Código Espaguete):** Rejeitado por violar as diretrizes da Constituição Técnica, dificultando futuras refatorações, manutenibilidade do código e isolamento de testes.

## Consequências Positivas
* **Baixo Custo de Infraestrutura:** Apenas uma instância de servidor de aplicação backend e um banco de dados unificado são necessários no MVP.
* **Velocidade de Desenvolvimento:** Simplicidade de refatorações locais de código e deploy único e simplificado.
* **Prontidão para Microserviços:** Como os módulos possuem barreiras lógicas claras e isolamento de banco de dados respeitado, a transição de um módulo pesado para um microserviço independente poderá ser feita com mínimo esforço arquitetural caso necessário.

## Consequências Negativas
* **Ponto Único de Falha:** Um erro crítico na execução de um módulo (como estouro de memória ou loop infinito) pode indisponibilizar temporariamente todo o backend do monólito.
* **Escalabilidade Indivisível:** Não é possível escalar apenas o módulo de maior consumo individual de recursos sem escalar toda a instância da aplicação.

## Riscos
* Risco de acoplamento acidental através de importações diretas e atalhos de desenvolvimento que quebrem as fronteiras dos módulos. Mitigado com code reviews detalhados e regras rígidas de lint de importação.

## Condições para Revisão Futura
Esta decisão deverá ser reavaliada se:
1. O tamanho da equipe de engenharia crescer além de 3 equipes/squads independentes trabalhando no mesmo código.
2. A carga computacional de um serviço assíncrono ou secundário (ex: processamento de notificações de WhatsApp) começar a degradar significativamente as requisições críticas síncronas de agendamento.
3. Surgirem requisitos legais ou técnicos de isolamento físico completo de processamento para determinados clientes de grande porte.
