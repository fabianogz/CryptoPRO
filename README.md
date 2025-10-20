# 🔐 CryptoPro - Sistema de Criptografia

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.13+-blue.svg" alt="Python 3.13+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Platform-Windows-lightgrey.svg" alt="Windows">
  <img src="https://img.shields.io/badge/GUI-Tkinter-orange.svg" alt="Tkinter GUI">
</div>

---

## 📋 Índice

* [Sobre](#-sobre)
* [Pré-requisitos](#-pré-requisitos)
* [Instalação](#-instalação)
* [Como Usar](#-como-usar)
* [Segurança](#-segurança)
* [Tecnologias](#-tecnologias)
* [FAQ](#-faq)
* [Licença](#-licença)

---

## 🔍 Sobre

**CryptoPro** é um sistema moderno de criptografia, desenvolvido em Python. Utiliza o algoritmo **AES-256-GCM** para garantir **confidencialidade, integridade e segurança máxima** na proteção de arquivos. Sua interface e funcionalidades garante uma experiência fluida e segura.

---

## 🚀 Características

* **AES-256-GCM**: Criptografia autenticada padrão militar
* **PBKDF2-SHA256**: Derivação de chave com 100.000 iterações
* **Salt aleatório**: Único por arquivo
* **Nonce exclusivo**: Previne ataques de replay
* **Verificação de integridade**: Detecta alterações nos arquivos
* **Corrupção de arquivo**: Senhas incorretas corrompem o arquivo
* **Validação em tempo real**: Verificação contínua de entrada

---

## 📋 Pré-requisitos

* **Python 3.13+**
* **Windows 10/11** (recomendado)
* **Pip** para gerenciamento de pacotes

> ⚠️ **Observação:** Linux/macOS podem funcionar parcialmente, mas o tema nativo não é garantido.

---

## ⚙️ Instalação

### 1️⃣ Clone ou baixe o projeto

```bash
git clone https://github.com/seu-usuario/cryptopro.git
cd cryptopro
```

### 2️⃣ Crie um ambiente virtual (recomendado)

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

**Conteúdo do `requirements.txt` sugerido:**

```
cryptography>=41.0.0
tkinterdnd2>=0.4.0
pillow>=10.0.0
```

### 4️⃣ Execute o programa

```bash
python run_cryptopro.py
```

---

## 📖 Como Usar

### 🔒 Criptografar Arquivo

1. **Inicie o CryptoPro**
2. **Selecione "Criptografar"**
3. **Adicione o arquivo**

   * Clique em "Selecionar Arquivo"
   * Ou arraste o arquivo para a área de drop
4. **Digite sua senha**

   * Use o botão 👁️ para alternar visibilidade
   * Senhas fortes (8+ caracteres) são recomendadas
5. **Clique em "Criptografar Arquivo"**

   * Arquivo será salvo como `arquivo.ext.encrypted`
   * 🔔 **Dica:** Sempre mantenha um backup do arquivo original

### 🔓 Descriptografar Arquivo

1. Altere para modo **"Descriptografar"**
2. Selecione o arquivo `.encrypted`
3. Digite a senha correta

   * ⚠️ Senha incorreta **corrompe o arquivo**
4. Clique em **"Descriptografar Arquivo"**

   * Arquivo original será restaurado

---

## 🔐 Segurança

### 🛡️ Algoritmos Utilizados

* **AES-256-GCM**: Criptografia autenticada
* **PBKDF2-SHA256**: Derivação de chave segura
* **Geradores criptográficos**: Para salt e nonce

### ⚠️ Aviso de Segurança

> **🚨 ATENÇÃO:** Senhas incorretas durante a descriptografia resultam em **corrupção do arquivo**, como medida de segurança.
> Sempre mantenha backups antes de criptografar seus arquivos.

### 🔒 Proteções Implementadas

* Bloqueio de cópia de senha
* Validação de entrada em tempo real
* Limpeza de memória após uso
* Verificação de integridade do arquivo

---

### 📄 Descrição dos Arquivos

| Arquivo               | Descrição                     | Responsabilidade             |
| --------------------- | ----------------------------- | ---------------------------- |
| run_cryptopro.py      | Ponto de entrada da aplicação | Inicialização e configuração |
| crypto_gui.py         | Interface gráfica completa    | UI/UX, eventos, validações   |
| crypto_module.py      | Motor de criptografia         | AES-256-GCM, segurança       |
| eye.png / hidden1.png | Ícones de senha               | Assets visuais               |

---

## 🛠️ Tecnologias

### 🐍 Backend

* **Python 3.13+**
* **Cryptography**: Implementação AES-256-GCM
* **Hashlib**: Funções de hash
* **Secrets**: Geração criptográfica

### 🎨 Interface

* **Tkinter**: GUI nativa
* **TkinterDnD2**: Drag & Drop
* **Pillow**: Processamento de imagens
* **CTypes**: Integração com Windows API

---

## ❓ FAQ / Dicas

* **O que fazer se a senha estiver incorreta?**
  Sempre mantenha um backup; senhas incorretas corrompem o arquivo.

* **Drag & Drop não funciona?**
  Verifique se o Python possui Tkinter corretamente instalado.

* **Posso usar em Linux/macOS?**
  Funciona parcialmente, mas o tema escuro nativo pode não ser aplicado.

---

## 📜 Licença

Projeto licenciado sob **MIT License** - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

<div align="center">
  <p><strong>🔐 CryptoPro - Protegendo seus arquivos com segurança</strong></p>
  <p>Desenvolvido por FG para a comunidade de segurança digital</p>
  <br>
  <img src="https://img.shields.io/badge/⭐_Star-this_repo-yellow.svg" alt="Star this repo">
  <img src="https://img.shields.io/badge/🤝_Contributing-welcome-brightgreen.svg" alt="Contributing welcome">
  <img src="https://img.shields.io/badge/🔒_Security-first-red.svg" alt="Security first">
</div>