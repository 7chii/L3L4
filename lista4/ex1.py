""" Faça um programa em para calcular as quatro operações, uma calculadora. Crie uma
função que retorne a soma de dois números passados por parâmetro, outra para
subtração, multiplicação e divisão respectivamente. Crie uma função chamada
“interface_calculadora”, onde o programa deverá pedir dois números ao usuário e a
operação desejada, se a a operação for soma deve ser chamado a função soma, e
assim para as outras opções."""

def interface_calculadora():
    numeroA = float(input("DIGITE O PRIMEIRO NUMERO: "))
    numeroB = float(input("DIGITE O SEGUNDO NUMERO: "))
    op = str(input("DIGITE A OPERACAO DESEJADA: "))

    if op == "+":
        print(soma(numeroA, numeroB))
    elif op == "-":
        return print(subtracao(numeroA, numeroB))
    elif op == "/":
        return print(div(numeroA, numeroB))
    elif op == "*":
        return print(multiplica(numeroA, numeroB))
    else:
        print("OPERACAO ILEGAL: VALOR NAO RECONHECIDO!!!")
    
    

def div(numeroA, numeroB):
    if (numeroB == 0):
        return "OPERACAO ILEGAL: DIVISAO POR ZERO!!! NAO PODE!!"
    return numeroA / numeroB

def multiplica(numeroA, numeroB):
    return numeroA * numeroB


def soma(numeroA, numeroB):
    return numeroA + numeroB

def subtracao(numeroA, numeroB):
    return numeroA - numeroB

interface_calculadora()
