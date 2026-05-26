"""Crie uma função que retorne o valor da expressão: 2/3 + 3/5 + 4/7 + 5/9 + … + n/m,
para um valor de n e m definido pelo usuário. No programa, verifique se o valor de n
definido pelo usuário é positivo (antes de chamar a função) e, caso não seja, solicite
outro valor repetidamente até ser fornecido um valor positivo.
"""
ready = False
def retornarExpNM(n, m):
    ans = 0.0
    n_in = 2
    m_in = 3
    while n_in <= n and m_in <= m:
        ans += n_in/m_in
        n_in += 1
        m_in += 2
    return ans

while not ready:
    n = float(input("INSIRA O VALOR DE N(>0): "))
    if(n > 0):
        ready = True
m = float(input("INSIRA O VALOR DE M: "))
print(retornarExpNM(n,m))


