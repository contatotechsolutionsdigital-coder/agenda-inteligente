# ADR 0005 - Estratégia de Interface Responsiva Adaptável ao Dispositivo

## Status
Aprovado

## Contexto
Os usuários da Agenda Inteligente acessam o sistema em diferentes cenários críticos: clientes realizam autoagendamento em dispositivos móveis (touch screens); profissionais de barbearia visualizam suas agendas rápidas no celular/tablet no salão; e administradores ou recepcionistas utilizam notebooks ou desktops para gestão financeira e cadastros. Uma interface simplesmente reduzida de tamanho em telas pequenas (escala linear simples) prejudica a usabilidade e a acessibilidade.

## Decisão
Implementaremos uma estratégia de **Design Responsivo Adaptável baseada em Tailwind CSS e React**. O frontend utilizará uma abordagem mobile-first fluida, mas adaptará dinamicamente a estrutura de seus layouts e componentes em breakpoints estratégicos para melhor usabilidade (por exemplo, tabelas detalhadas de faturamento colapsarão em cards verticais independentes em telas menores, e menus de navegação laterais se transformarão em abas ou menus inferiores fixos em celulares).

## Alternativas Consideradas
* **Criação de Aplicações Separadas (ex: app.agenda.smart e m.agenda.smart):** Rejeitado por duplicar o código de interface, aumentar custos de infraestrutura e complicar o pipeline de build e deploy do frontend.
* **Redução de Escala Simples (Design Fixo Responsivo Básico):** Rejeitado por prejudicar a experiência do profissional e do cliente em telas pequenas, gerando erros de toques em botões colados e dificultando a leitura rápida da agenda.

## Consequências Positivas
* **Código de Interface Único:** Facilidade de deploy e atualizações de layout centralizadas em um único repositório SPA.
* **Instalabilidade PWA:** Permite empacotar o mesmo site em um Progressive Web App instalável no Android/iOS, oferecendo atalhos rápidos de tela inicial a baixo custo de desenvolvimento.
* **Experiência de Usuário Premium:** Layouts pensados contextualizadamente para toques físicos (touch screen) em celulares e navegação avançada de teclado e mouse em desktops.

## Consequências Negativas
* **Maior Complexidade de CSS:** Exige dos desenvolvedores total atenção às regras de classes utilitárias responsivas do Tailwind CSS e validação cruzada em múltiplos navegadores.
* **Overhead de Renderização DOM:** Ocultar elementos desktop pesados com classes utilitárias (como `hidden md:block`) mantém esses elementos na árvore DOM, podendo consumir mais memória do celular do cliente.

## Riscos
* Risco de lentidão de renderização de telas complexas de calendário/agenda em celulares antigos. Mitigado usando renderização condicional lógica de React (com hooks de tamanho de janela para desmontar layouts pesados não utilizados) em vez de ocultá-los apenas por CSS.

## Condições para Revisão Futura
Esta decisão deverá ser reavaliada se:
1. Os requisitos do profissional móvel exigirem uso profundo e pesado de recursos de hardware nativos (como leitura de cartões via Bluetooth, impressão direta em impressoras térmicas locais ou notificações push em segundo plano offline altamente complexas) que justifiquem o desenvolvimento de um aplicativo mobile nativo dedicado (ex: React Native).
