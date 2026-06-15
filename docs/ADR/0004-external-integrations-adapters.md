# ADR 0004 - Arquitetura de Portas e Adaptadores para Integrações Externas

## Status
Aprovado

## Contexto
O ecossistema da Agenda Inteligente interage diretamente com gateways de pagamento para cobranças e APIs de WhatsApp para disparo de lembretes ativos e confirmações. Se acoplarmos a lógica do sistema diretamente aos SDKs de fornecedores específicos (ex: Twilio, Stripe, Asaas), ficaremos dependentes de suas APIs e teremos imensa dificuldade para trocar de fornecedor ou homologar novas rotas de mensagens.

## Decisão
Adotaremos o padrão arquitetural de **Portas e Adaptadores (Arquitetura Hexagonal)** para todas as conexões com serviços externos. A lógica de negócios da aplicação consumirá estritamente interfaces abstratas (Portas, como `MessagingGateway` e `PaymentGateway`). Cada fornecedor de serviço homologado implementará um adaptador específico (ex: `TwilioAdapter`, `StripeAdapter`) responsável por traduzir as chamadas internas para a API proprietária do fornecedor e formatar os retornos e tratamento de erros no padrão da nossa aplicação.

## Alternativas Consideradas
* **Chamadas Diretas a SDKs nos Controllers/Serviços de Domínio:** Rejeitado pois acoplaria regras de negócio de agendamento e finanças às alterações de contratos e modelos de dados de terceiros, gerando retrabalho e fragilidade no código.

## Consequências Positivas
* **Independência Tecnológica:** Possibilidade de substituir o gateway de pagamento ou a API de envio de WhatsApp a qualquer momento com zero alteração na lógica de negócios principal da aplicação.
* **Testabilidade Elevada:** Facilidade para criar Mocks/Fakes das portas de integração nos testes automatizados, permitindo testar fluxos de agendamento e lembretes de forma determinística sem realizar requisições HTTP reais de cobrança ou disparo de mensagens.
* **Multi-provedores:** Facilidade para habilitar diferentes provedores dinamicamente por região ou plano.

## Consequências Negativas
* **Overhead de Desenvolvimento:** Exigência de criar classes adicionais, interfaces e conversores de DTOs para cada novo fornecedor.
* **Abstração Limitada:** Risco de nivelar as funcionalidades das integrações por baixo, omitindo recursos exclusivos de um determinado gateway para manter a porta comum simples.

## Riscos
* Risco de surgirem comportamentos assíncronos ou retornos de erros muito discrepantes entre fornecedores que quebrem as premissas da interface genérica. Mitigado mantendo contratos de portas simples e testes de contrato e integração completos para cada novo adaptador criado.

## Condições para Revisão Futura
Esta decisão deverá ser reavaliada se:
1. Surgirem integrações complexas cujos fluxos de interação interativa (como negociações financeiras em múltiplas etapas baseadas em fluxos específicos de um único provedor) tornem a abstração por interface comum inviável ou excessivamente poluída com especializações.
