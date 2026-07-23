# ViteVenom: 7 Pacotes npm Falsos Usam Blockchain Para Distribuir RATs

**Fonte**: Byteiota
**URL**: https://byteiota.com/vitevenom-7-fake-npm-packages-use-blockchain-to-deliver-rats/
**Data**: 2026-07-22
**Tema**: javascript

## Resumo
Pesquisadores identificaram 7 pacotes npm maliciosos (coletivamente chamados "ViteVenom") que se passam por utilitários legítimos do Vite, mas usam blockchain como infraestrutura de comando e controle (C2) para entregar Remote Access Trojans (RATs) em máquinas de developers Vite.

A campanha é sofisticada: os endereços C2 são contratos smart contract em chains públicas (Ethereum, BNB Chain), tornando o bloqueio de IPs/CDNs tradicional ineficaz. A infecção começa quando o developer roda o pacote via `npm install` em um projeto Vite, e o payload abre um shell reverso persistente. A descoberta reforça a tendência de malware supply-chain voltado para developers.

## Por que importa
Para developers JS/TS, é mais um alerta sobre o risco de supply chain em npm. É também uma escalada técnica interessante: usar blockchain como C2 dificulta a takedown porque a infraestrutura é imutável e distribuída. Recomendações: npm audit, lockfile review, evitar pacotes com poucos downloads, e considerar lockfiles determinísticos com verificação de assinatura.
