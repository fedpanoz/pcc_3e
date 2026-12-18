linguaggi_favoriti = {
    'pino':['java'],
    'sara':['python', 'haskell', 'assembly', 'fortran'], 
    'pietro':['lisp', 'ocalm'], 
    'giampaolo':['ruby', 'C++']
}

for nome, linguaggio in linguaggi_favoriti.items():
    print(f"il linguaggio favorito di {nome} is: ")
    for lang in linguaggio:
        print(lang)