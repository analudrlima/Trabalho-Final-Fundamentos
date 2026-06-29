"""
1. Cálculo Fatorial Recursivo
Implemente a função que calcula o fatorial de um número inteiro não negativo n.

Requisitos de Código e Relatório:

Implemente a função fatorial(n) de forma recursiva.
No relatório, para n=4:

● Identifique o Caso Base que impede a recursão de ser infinita.
● Explique o Passo Recursivo (como o problema F(n) é reduzido ao
problema F(n−1)).
● Faça um rastreio manual das chamadas, mostrando a ordem em que as funções são
chamadas e o resultado final.
"""
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)
n = int(input("Digite um número inteiro não negativo para calcular o fatorial: "))
print(f"O fatorial de {n} é: {fatorial(n)}")