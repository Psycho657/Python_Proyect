print("Bienvenido a mi Calculadora")
while True:

	a = int(input("Cual es tu primer numero?: "))
	b = int(input("Cual es tu segundo numero?: "))
	op = input("Que operacion quieres hacer?(+-*/): ")

	if op == "+":
		print("Resultado:", a+b)
	elif op == "-":
		print("Resultado:", a-b)
	elif op == "*":
		print("Resultado:", a*b)
	elif op == "/":
		if b != 0:
			print("Resultado:", a/b)
		else:
			print("No se puede dividir entre 0 bro")
	elif op.lower() == "salir":
		print("Saliendo...")
		break

	else:
		print("No se puede eso")


