def emails_duplicados(person):
    contagem = {}

    #Conta quantas vezes cada e-mail aparece
    for registro in person:
        email = registro["email"]

        if email in contagem:
            contagem[email] += 1
        else:
            contagem[email] = 1

    #Guarda apenas os e-mails repetidos
    resultado = []

    for email, quantidade in contagem.items():
        if quantidade > 1:
            resultado.append(email)

    return resultado


#Teste 1
person = [
    {"id": 1, "email": "a@b.com"},
    {"id": 2, "email": "c@d.com"},
    {"id": 3, "email": "a@b.com"}
]

print(emails_duplicados(person))


#Teste 2
person = [
    {"id": 1, "email": "a@b.com"},
    {"id": 2, "email": "c@d.com"},
    {"id": 3, "email": "a@b.com"},
    {"id": 4, "email": "f@d.com"},
    {"id": 5, "email": "f@d.com"},
    {"id": 6, "email": "c@d.com"}
]

print(emails_duplicados(person))