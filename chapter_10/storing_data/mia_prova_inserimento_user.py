from pathlib import Path
import json

oggetto = Path('C:/Users/zizza/Documents/GitHu/pcc_3e/chapter_10/storing_data/mia_prova_inserimento_user.py')
utente = input('Dimmi il tuo nome')
contenuto = json.dumps(utente)
oggetto.write_text(contenuto)
