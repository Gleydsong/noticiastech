# Sub-Issues no GitHub: Melhoria na Gestão de Issues

**Fonte**: GitHub Engineering Blog
**URL**: https://github.blog/engineering/architecture-optimization/introducing-sub-issues-enhancing-issue-management-on-github/
**Data**: 2026-07-20
**Tema**: programacao

## Resumo
O GitHub lançou a feature "sub-issues" — capacidade de criar issues filhas dentro de uma issue pai, com hierarquia, acompanhamento de progresso agregado, e vinculação a PRs específicos. A feature foi iterada ao longo de 18 meses, e o time publicou um post detalhando o processo de desenvolvimento — incluindo o uso de sub-issues para construir a própria feature de sub-issues.

A funcionalidade é uma resposta a pedidos antigos da comunidade e compete com ferramentas externas (ZenHub, Linear) que já ofereciam funcionalidades similares. Está disponível em repositórios públicos e privados, com API estável para integrações.

## Por que importa
Sub-issues mudam a forma como times grandes gerenciam épicos e milestones — descompondo tarefas complexas em unidades menores e visíveis. É também um caso interessante de "dogfooding": o time do GitHub usou a própria feature em desenvolvimento. Para projetos open source, pode melhorar transparência e produtividade de maintainers.
