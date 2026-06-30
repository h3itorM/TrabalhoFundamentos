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
if __name__ == "__main__":
    lista = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print("Lista disponível:", lista)
    try:
        alvo = int(input("Digite o valor que deseja buscar: "))
        resultado = busca_binaria(lista, alvo, 0, len(lista) - 1)
        if resultado != -1:
            print(f"Valor encontrado no índice: {resultado}")
        else:
            print("Valor não encontrado na lista.")
    except ValueError:
        print("Por favor, insira um número inteiro válido.")
