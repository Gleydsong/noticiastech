# GitHub Adiciona Segurança Pós-Quântica Para SSH

**Fonte**: GitHub Engineering Blog
**URL**: https://github.blog/engineering/platform-security/post-quantum-security-for-ssh-access-on-github/
**Data**: 2026-07-20
**Tema**: programacao

## Resumo
O GitHub ativou suporte a métodos de troca de chave pós-quânticos para acesso SSH, sendo uma das primeiras grandes plataformas a fazê-lo em escala. A mudança usa o algoritmo híbrido ML-KEM (Kyber) em conjunto com X25519, oferecendo resistência contra futuros ataques quânticos sem sacrificar compatibilidade com clientes SSH atuais.

A medida prepara o terreno para a "Y2Q" (year of quantum): o momento em que computadores quânticos criptograficamente relevantes forem capazes de quebrar RSA/ECC. A NIST já padronizou ML-KEM em 2024, e o GitHub está entre os primeiros a usar o padrão em produção.

## Por que importa
GitHub é a maior plataforma de código do mundo, e a mudança estabelece precedente para o resto da indústria. Para developers e empresas, é a hora de auditar dependências de SSH, TLS e assinaturas digitais em sistemas críticos — começar migração para criptografia pós-quântica antes que o mercado force.
