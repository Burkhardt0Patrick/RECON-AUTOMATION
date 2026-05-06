# 🐍 Recon Automation

Ferramenta simples de **Reconhecimento de Rede (OSINT + Port Scanner)** feita em Python.

---

## 🎯 Objetivo

Este projeto tem como objetivo automatizar o reconhecimento básico de redes, ajudando no aprendizado de:

- Redes de computadores
- Segurança ofensiva
- OSINT (Open Source Intelligence)
- Programação em Python

---

## ⚙️ Funcionalidades

- Resolução de domínio para IP
- TCP Port Scanner (sem Nmap)
- Identificação de serviços comuns (SSH, HTTP, etc.)
- Banner Grabbing
- Captura de HTTP Headers
- Uso de multithreading para maior velocidade

---

## 🚀 Como usar

### 1. Instalar dependências
```bash
pip install -r requirements.txt

---

📌 Exemplo de uso
Alvo: scanme.nmap.org

IP encontrado: 45.33.32.156

[OPEN] Porta 22 -> SSH
SSH-2.0-OpenSSH_6.6.1p1

[OPEN] Porta 80 -> HTTP
HTTP/1.1 200 OK
Server: Apache
