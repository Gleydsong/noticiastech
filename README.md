# 📰 noticiastech

Digest diário automático de notícias de **tecnologia**, **cybersecurity**, **IA**, **programação**, **JavaScript** e **Node.js**.

Atualizado todo dia às **8h Europe/Lisbon** via Hermes Agent cron job.

## Temas

- [Tecnologia](./tecnologia/README.md)
- [Cybersecurity](./cybersecurity/README.md)
- [IA](./ia/README.md)
- [Programação](./programacao/README.md)
- [JavaScript](./javascript/README.md)
- [Node.js](./nodejs/README.md)

## Como funciona

- **Cron job Hermes**: roda diariamente às 8h Europe/Lisbon (07:00 UTC no inverno, 07:00 UTC no verão — `TZ=Europe/Lisbon` cuida do DST)
- **Coleta**: o agente usa `web_search` + `web_extract` (built-in do Hermes, sem API key externa) para puxar headlines das fontes RSS/oficiais
- **Saída**: `<tema>/AAAA-MM-DD/NN-titulo.md` + `README.md` do dia com resumo e links
- **Idempotente**: se a pasta do dia já existe, pula (não duplica)
- **Local**: `~/noticiastech/` no container Hermes (push manual via `git push` se quiser espelhar pro GitHub)

## Estrutura de saída exemplo

```
cybersecurity/
└── 2026-07-23/
    ├── README.md           # resumo + 5-10 headlines do dia
    ├── 01-cve-critico-openSSL.md
    ├── 02-breach-mgm-resorts.md
    └── 03-novo-ransomware-bloody.md
```

## Fontes por tema

- **Tecnologia**: Hacker News, The Verge, Ars Technica, Wired, TechCrunch
- **Cybersecurity**: The Hacker News, Krebs on Security, Bleeping Computer, Dark Reading, CISA, The Register
- **IA**: OpenAI, Anthropic, DeepMind, Hugging Face, MIT Tech Review, The Batch, arXiv cs.AI/LG
- **Programação**: HN Best, Dev.to, Lobsters, GitHub Engineering
- **JavaScript**: JavaScript Weekly, Echo JS, HN js
- **Node.js**: Node.js Blog, HN node.js, This Week in Node
