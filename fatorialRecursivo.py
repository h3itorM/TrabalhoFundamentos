def fatorial(n): 
	if n == 0 or n == 1: 
		return 1 
	elif n < 0: 
		return ('Não existe fatorial de número negativo. \nA operação de fatorial é definida estritamente para o conjunto dos números naturais.') 
	else: 
		return n * fatorial(n - 1) 
num = int(input('Insira um número para calcular seu fatorial:')) 
print(fatorial(num))

