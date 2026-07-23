# Novo Malware msaRAT Usa Chrome e Edge Como Proxy para Tráfego C2

**Fonte**: Bleeping Computer
**URL**: https://www.bleepingcomputer.com/news/security/new-msarat-malware-uses-chrome-edge-browsers-to-route-c2-traffic/
**Data**: 2026-07-23
**Tema**: cybersecurity

## Resumo
Pesquisadores identificaram o msaRAT, um novo Remote Access Trojan (RAT) que utiliza extensões maliciosas em navegadores Chrome e Edge para rotear tráfego de comando e controle (C2) por dentro de conexões HTTPS aparentemente legítimas. A técnica permite que o malware se esconda dentro do tráfego de uso normal do navegador.

A infecção inicial ocorre via downloaders disfarçados, e o payload instala uma extensão com permissões amplas, capaz de exfiltrar cookies, tokens de sessão, dados de carteiras cripto e screenshots. Detecções tradicionais baseadas em rede falham porque o tráfego C2 sai pela mesma porta 443 usada pelo navegador.

## Por que importa
A tática "browser as proxy" burla EDRs e firewalls que confiam no tráfego HTTPS de browsers conhecidos. Para equipes de segurança, a recomendação é auditar extensões instaladas, aplicar políticas de extensão allowlist e monitorar picos incomuns de uso de CPU/rede por processos do navegador.
