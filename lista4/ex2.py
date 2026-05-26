lista = []
n = int(input("INSIRA QNT NUMEROS DA LISTA: "))
for i in range(0, n):
    readNum = int(input())
    lista.append(readNum)

def retornarMaiorCompSeqCresc(lista):
    contagem = 1
    listaContagens = []
    for i in range(1, len(lista)):
        if (int(lista[i-1])<int(lista[i])):
            contagem+=1
        else:
            listaContagens.append(contagem)
            contagem = 1
    listaContagens.append(contagem)
    return max(listaContagens)

print(retornarMaiorCompSeqCresc(lista))