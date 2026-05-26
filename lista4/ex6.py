"""Crie uma função para calcular e imprimir os n primeiros números de Tribonacci. A
série de Tribonacci consiste em: 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504,... Para
calcula-la o primeiro elemento vale 1, o segundo elemento vale 1, o terceiro elemento
vale 2, e daí por diante.
Assim, o i-ésimo elemento vale o (i-1)-ésimo elemento somado ao (i-2)-ésimo elemento
somado ao (i-3)-ésimo elemento. Exemplo, 13=7+4+2. Observe que n deve ser positivo"""

def tribonacci(qnt):
    count = 0
    num1 = 1
    num2 = 1
    num3 = 2
    print(num1)
    print(num2)
    print(num3)
    while count != qnt:
        proxNum = num1 + num2 + num3
        print(proxNum)
        num1 = num2
        num2 = num3
        num3 = proxNum
        count += 1
tribonacci(10)