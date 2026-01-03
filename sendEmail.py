#Script para envio de emails através da porta 587 usando TLS e utilizando autenticação comusuário e senha
#Este script foi testado na versão 3.11 do Python
import smtplib

sender = "" # From da mensagem
receiver = [""] # Destinatarios do email , pode ser uma lista
subject = "Assunto do Email enviado" # Assunto do email
body = "Este texto vai aparecer no corpo da mensagem."
userSmtp="" #Usuário SMTPRelay para o envio de emails
passwdUserSmtp=""# Senha do Usuário SMTPRelay
# Tranformando o email em uma string para ser tratado pela função
message = f"""\
From: {sender}
To: {", ".join(receiver)}
Subject: {subject}

{body}
"""

try:
    server = smtplib.SMTP("smtpprdo.prodemge.gov.br", 587)
    server.ehlo()
    server.starttls() # Iniciando a comunicação segura com TLS
    server.login(userSmtp, passwdUserSmtp) # Passando o usuário e senha para autenticação
    server.sendmail(sender, receiver, message)
    print("Email Enviado com Sucesso!!")
except smtplib.SMTPException as e:
    print(f"Erro: Não foi possível enviar o email. {e}")
finally:
    server.quit()
