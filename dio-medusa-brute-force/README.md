# Desafio DIO — Força bruta com Medusa (estudo e mitigação)

Repositório do desafio prático de segurança da DIO. A ideia aqui é documentar os cenários de ataque de força bruta com Medusa no Kali Linux (FTP, formulário web no DVWA e password spraying em SMB), junto com as medidas para evitar esse tipo de problema na prática.

Todos os comandos abaixo são referência de estudo para ambiente de laboratório isolado (VMs em rede *Host-Only* no VirtualBox). Nenhum teste deve ser feito fora de um ambiente autorizado.

## Arquitetura do lab

```mermaid
flowchart LR
    A[Kali Linux<br/>Medusa / Nmap] -->|Rede Host-Only| B[Alvo de Lab<br/>Metasploitable 2 / DVWA]
    B --> C[Serviços:<br/>FTP 21 | HTTP 80 | SMB 445]