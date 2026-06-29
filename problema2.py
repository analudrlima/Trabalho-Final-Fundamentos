"""
2. Busca Binária Recursiva
Implemente a Busca Binária (Binary Search) em um array (ou lista) ordenado de forma
recursiva.

Requisitos de Código e Relatório
Implemente a função busca_binaria(array, valor, inicio, fim) de forma recursiva.

 No relatório, explique:

● Por que é importante que o array esteja ordenado para que a recursão funcione.
● Como o Caso Recursivo garante que o problema fique menor a cada chamada (ou
seja, como a lista é "cortada" na metade).
● Qual é o Caso Base de sucesso (o valor foi encontrado) e o Caso Base de falha (o
valor não está na lista).
"""
def busca_binaria(array, valor, inicio, fim):
    if inicio > fim:
        return -1 
    
    meio = (inicio + fim) // 2
    
    if array[meio] == valor:
        return meio
    
    elif array[meio] > valor:
        return busca_binaria(array, valor, inicio, meio - 1)
    else:
        return busca_binaria(array, valor, meio + 1, fim)

lista_ordenada = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
resultado = busca_binaria(lista_ordenada, 23, 0, len(lista_ordenada) - 1)
print(f"Índice encontrado: {resultado}")
