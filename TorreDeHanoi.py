def hanoi(n: int, origin: str, destiny: str, helper: str) -> None:
    if n == 1:
        print(f"Mover disco 1 da torre {origin} para a torre {destiny}")
        return
    hanoi(n - 1, origin, helper, destiny)
    print(f"Mover disco {n} da torre {origin} para a torre {destiny}")
    hanoi(n - 1, helper, destiny, origin)
if __name__ == "__main__":
    print("========================================")
    print("             TORRE DE HANOI      ")
    print("========================================")
    try:
        num_discos = int(input("Digite o número de discos para o jogo: "))
        if num_discos <= 0:
            print("Erro: O número de discos deve ser maior que zero.")
        else:
            print(f"\nIniciando a resolução para {num_discos} discos...")
            print("----------------------------------------")
            hanoi(num_discos, origin="A", destiny="C", helper="B")
            print("----------------------------------------")
            print(f"Concluido! Total de movimentos: {2**num_discos - 1}")
    except ValueError:
        print("Erro: Entrada invalida. Por favor, digite um numero inteiro.")
