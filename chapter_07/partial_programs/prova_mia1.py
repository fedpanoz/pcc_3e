print('Gioco ripetere')
attivo = True
while attivo:
    messaggio = input('dimmi qualcosa\n')
    if messaggio != 'quit':
        print(messaggio)
    else:
        attivo = False
        