# CLI Email Sender com Suporte a Threads (SMTP)

Este projeto consiste em uma ferramenta de linha de comando (CLI) desenvolvida em Python para o envio automatizado de e-mails via servidor SMTP (Gmail).

A principal característica desta ferramenta é o gerenciamento inteligente de **Threads (Conversas)**. O sistema armazena localmente os identificadores (`Message-ID`) dos e-mails enviados. Caso o usuário envie uma nova mensagem com o mesmo assunto de um envio anterior, o script automaticamente configura os cabeçalhos SMTP para que a nova mensagem seja agrupada como uma **resposta** à conversa original na caixa de entrada do destinatário.

## 📋 Funcionalidades

*   **Envio via Terminal:** Execução rápida via linha de comando.
*   **Gestão de Threads:** Agrupamento automático de e-mails com o mesmo assunto.
*   **Segurança:** A senha não é armazenada no código-fonte, sendo lida de um arquivo local externo.
*   **Flexibilidade:** Suporte para envio a um destinatário padrão ou a um destinatário específico informado via argumento.

---

## 🔐 Configuração de Segurança (Google Gmail)

Para utilizar este script com uma conta Gmail, não é possível utilizar sua senha de login convencional devido aos protocolos de segurança modernos (OAuth2). É necessário gerar uma **Senha de Aplicativo**. Siga o procedimento abaixo:

### 1. Ativar Verificação em Duas Etapas (2FA)
O Google exige que a autenticação de dois fatores esteja ativa para permitir senhas de aplicativos.
1.  Acesse sua [Conta do Google](https://myaccount.google.com/).
2.  Navegue até a aba **Segurança**.
3.  Na seção "Como você faz login no Google", ative a **Verificação em duas etapas**.

### 2. Gerar Senha de Aplicativo (App Password)
1.  Ainda na aba **Segurança**, utilize a barra de busca no topo da página e procure por **"Senhas de app"**.
2.  Caso solicitado, faça login novamente.
3.  No campo "Nome do app", insira um nome para identificação (ex: `Python Script`).
4.  Clique em **Criar**.
5.  O Google gerará uma senha de 16 caracteres. **Copie esta senha**, ela será utilizada na configuração local.

---

## ⚙️ Instalação e Configuração

Siga os passos abaixo para configurar o ambiente e transformar o script em um comando nativo do Ubuntu.

### 1. Preparação dos Arquivos
Clone este repositório ou crie os arquivos em um diretório seguro em seu sistema (sugerimos `~/scripts/bot_email`).

1.  Abra o arquivo `enviar_email.py` e edite as constantes no início do código:
    ```python
    EMAIL_ORIGEM = 'seu_email@gmail.com'
    EMAIL_DESTINO_PADRAO = 'email_padrao@exemplo.com'
    ```

2.  Crie um arquivo chamado `password.txt` no **mesmo diretório** do script.
3.  Cole a **Senha de Aplicativo** gerada anteriormente dentro deste arquivo (sem espaços ou quebras de linha adicionais).

### 2. Instalação como Comando do Sistema (Ubuntu/Linux)
Para executar o script de qualquer diretório usando um comando personalizado (ex: `mandaremail`), utilizaremos um link simbólico.

Abra o terminal e execute os seguintes comandos:

**Passo A: Criar diretório e mover arquivos (Opcional, se ainda não o fez)**
```bash
mkdir -p ~/scripts/bot_email
# Mova seus arquivos .py e .txt para esta pasta