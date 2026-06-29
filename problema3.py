"""
3. Torres de Hanói
Implemente o algoritmo recursivo que resolve o clássico problema das Torres de Hanói,
listando a sequência de movimentos necessários para transferir N discos de um pino de
origem para um pino de destino.

Requisitos de Código e Relatório:

Implemente a função hanoi(n, origem, destino, auxiliar) que imprime cada movimento
(ex: "Mover disco 1 de A para C").
No relatório, para N discos:

● Explique a lógica de "três passos" da função recursiva (Mover N−1 para
o pino auxiliar, mover o disco N, mover N−1 do auxiliar para o destino).
● Justifique: Qual é o Caso Base que permite que a recursão comece a
"desenrolar" (ou seja, o que acontece quando N=1)?
"""

def hanoi(n, origem, destino, auxiliar):
    if n == 1:
        print(f"Mover disco 1 de {origem} para {destino}")
        return

    hanoi(n - 1, origem, auxiliar, destino)

    print(f"Mover disco {n} de {origem} para {destino}")

    hanoi(n - 1, auxiliar, destino, origem)


n = int(input("Digite a quantidade de discos: "))

hanoi(n, "A", "C", "B")