# TypeScript 6.0: O Que Muda Para Projetos Node.js

**Fonte**: Node Weekly
**URL**: https://nodeweekly.substack.com/p/node-weekly-issue-155
**Data**: 2026-07-22
**Tema**: nodejs

## Resumo
Node Weekly #155 destaca a chegada do TypeScript 6.0 RC e o que isso significa para o ecossistema Node.js. O port em Go (previsto para 7.0) promete builds 10x mais rápidos, e ferramentas como ts-node, tsx, e ts-node-dev precisam se adaptar. O RC tem 20-40% de ganho de performance já só com reorganizações internas.

A edição também traz dicas práticas para devs Node.js sobre quando migrar de CommonJS para ESM (a maioria dos projetos novos já pode), e como tirar proveito de Node 22+ (test runner nativo, fetch global, permission model experimental).

## Por que importa
TypeScript é a linguagem dominante em projetos Node.js modernos, e o salto de performance do compilador tem efeito cascata em todo o ciclo de desenvolvimento. Para projetos que usam `tsc --watch` em hot reload, ou monorepos com build incremental, o ganho pode mudar workflows inteiros. Para empresas, é hora de testar o RC em projeto pequeno antes de planejar migração em escala.
