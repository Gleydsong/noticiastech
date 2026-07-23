# CISA Exige Ação Urgente Contra Falha RCE Ativamente Explorada no Langflow

**Fonte**: CISA
**URL**: https://www.cisa.gov/news-events/cybersecurity-advisories
**Data**: 2026-07-22
**Tema**: cybersecurity

## Resumo
A CISA adicionou duas novas vulnerabilidades ao seu catálogo KEV (Known Exploited Vulnerabilities), incluindo uma falha crítica de Remote Code Execution (RCE) no Langflow, framework open source usado para construir aplicações com LLMs. A agência ordena que agências federais apliquem patches imediatamente, e recomenda que todas as organizações que usam Langflow em produção façam o mesmo.

A falha permite a atacantes não autenticados executar código arbitrário no servidor, frequentemente exposto em ambientes de desenvolvimento e staging sem autenticação robusta. A exploração ativa foi detectada por múltiplas equipes de threat intelligence, com indícios de uso por atores ransomware.

## Por que importa
Langflow é popular em projetos de IA agêntica e prototipagem rápida — frequentemente deployado sem hardening adequado. Como muitos desses servidores ficam expostos à internet, a janela entre divulgação e exploração em massa costuma ser de horas, não dias. É um caso clássico de "shadow AI" trazendo vulnerabilidades de aplicações web tradicionais para o stack de IA.
