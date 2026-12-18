from pathlib import Path
import json
nome = input('dimmi il tuo nome\n')
oggetto = Path('Mio_nome.json')
contenuto = json.dumps(nome)
oggetto.write_text(contenuto)

oggetto2 = Path('Mio_nome.json')
contenuto2 = json.loads(oggetto2.read_text())
print(contenuto2)