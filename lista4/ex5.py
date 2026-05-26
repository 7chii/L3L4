"""Escreva uma função que recebe uma lista B com n elementos (sem repetições) e um
índice k (onde 0 <= k < n) e tem como saída o índice do elemento mínimo entre B[k],
B[k+1], ..., B[n-1].
Ex: B[6,2,9,4,6,11,2,3] e k=3 → índice 6 (que equivale ao elemento 2)
"""

B = [6, 2, 9, 4, 6, 11, 2, 3]

def menorDaLista(lista, start):
    sublista = lista[start:]
    menorValorDaLista = min(sublista)
    for i in range(start, len(lista)):
        if lista[i] == menorValorDaLista:
            return i

print(menorDaLista(B,3))