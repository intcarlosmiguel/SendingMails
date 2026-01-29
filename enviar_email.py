#!/usr/bin/env python3
import smtplib
import json
import os
import sys
import argparse
import re
from email.message import EmailMessage
from email.utils import make_msgid

# ================= CONFIGURAÇÕES =================
EMAIL_ORIGEM = 'seu_email@gmail.com'  # <--- EDITE AQUI
EMAIL_DESTINO_PADRAO = 'destinatario_padrao@exemplo.com' # <--- EDITE AQUI

# --- CORREÇÃO DE CAMINHO (CRÍTICO PARA COMANDO LINUX) ---
# realpath resolve o link simbólico e pega a pasta real onde o script está
DIRETORIO_BASE = os.path.dirname(os.path.realpath(__file__))

ARQUIVO_DB = os.path.join(DIRETORIO_BASE, 'historico_emails.json')
ARQUIVO_SENHA = os.path.join(DIRETORIO_BASE, 'password.txt')
# ========================================================

def validar_email(email):
    """Verifica se é um e-mail válido usando Regex"""
    padrao = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return True if re.match(padrao, email) else False

def pegar_senha():
    """Lê a senha do arquivo password.txt na mesma pasta do script"""
    if not os.path.exists(ARQUIVO_SENHA):
        print(f"❌ Erro Crítico: O arquivo de senha não foi encontrado.")
        print(f"O script esperava encontrar o arquivo aqui:\n-> {ARQUIVO_SENHA}")
        sys.exit(1)
    
    with open(ARQUIVO_SENHA, 'r', encoding='utf-8') as f:
        # .strip() remove espaços e quebras de linha que causam erro de login
        return f.read().strip()

def carregar_historico():
    if not os.path.exists(ARQUIVO_DB):
        return {}
    try:
        with open(ARQUIVO_DB, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def salvar_historico(historico):
    with open(ARQUIVO_DB, 'w', encoding='utf-8') as f:
        json.dump(historico, f, indent=4, ensure_ascii=False)

def enviar_email(destinatario, assunto_chave, corpo_mensagem):
    senha_app = pegar_senha()
    historico = carregar_historico()
    msg = EmailMessage()
    
    msg['From'] = EMAIL_ORIGEM
    msg['To'] = destinatario
    msg.set_content(corpo_mensagem)

    # Lógica de Thread (Agrupamento de E-mail)
    if assunto_chave in historico:
        print(f"🔄 Assunto '{assunto_chave}' encontrado. Respondendo thread anterior...")
        id_original = historico[assunto_chave]
        
        msg['Subject'] = f"Re: {assunto_chave}" 
        msg['In-Reply-To'] = id_original
        msg['References'] = id_original
        msg['Message-ID'] = make_msgid() 
    else:
        print(f"🆕 Assunto novo. Criando novo thread para: {destinatario}")
        msg['Subject'] = assunto_chave
        novo_id = make_msgid()
        msg['Message-ID'] = novo_id
        
        historico[assunto_chave] = novo_id
        salvar_historico(historico)

    # Conexão e Envio
    try:
        # print("Conectando ao Gmail...")
        with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ORIGEM, senha_app)
            smtp.send_message(msg)
            print("✅ E-mail enviado com sucesso!")
            
    except smtplib.SMTPAuthenticationError:
        print("❌ Erro de Login: Verifique se a senha no password.txt está correta.")
    except Exception as e:
        print(f"❌ Erro desconhecido: {e}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Ferramenta de envio de e-mail via terminal.')
    parser.add_argument('dados', nargs='+', help='Argumentos: [Email] "Assunto" "Mensagem"')

    args = parser.parse_args()
    lista = args.dados
    qtd = len(lista)

    if qtd == 2:
        # Modo Padrão: "Assunto" "Mensagem" -> Envia para o padrão
        enviar_email(EMAIL_DESTINO_PADRAO, lista[0], lista[1])

    elif qtd == 3:
        # Modo Custom: "email@x.com" "Assunto" "Mensagem"
        if not validar_email(lista[0]):
            print(f"❌ Erro: '{lista[0]}' não parece ser um e-mail válido.")
            sys.exit(1)
        
        enviar_email(lista[0], lista[1], lista[2])

    else:
        print("❌ Quantidade de argumentos inválida.")
        print("Uso 1: mandaremail 'Assunto' 'Mensagem'")
        print("Uso 2: mandaremail pessoa@email.com 'Assunto' 'Mensagem'")