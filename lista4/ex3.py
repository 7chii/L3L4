"""Faça um programa que solicite ao usuário números e os armazene em um vetor de
20 posições. Crie uma função que recebe o vetor preenchido e substitua todas as
ocorrências de valores negativos por zero, as ocorrências de valores menores do que
10 por 1 e as demais ocorrências por 2.
"""
lista = []
for i in range(0, 20):
    readNum = int(input())
    lista.append(readNum)

def filtroValores(lista):
    listaTransformada = []
    for i in range(0, len(lista)):
        if (int(lista[i]) < 0):
            numInsert = 0
        elif (int(lista[i]) < 10):
            numInsert = 1
        else:
            numInsert = 2
        listaTransformada.append(numInsert)
    return listaTransformada

print(filtroValores(lista))