#calculadora
print("Calculadora em Python")

numero1 = float(input("digite o primeiro número: "))
numero2 = float(input("digite o segundo número: "))

operacao = input("digite a operação( +,  -,  *,  / ): ")

match operacao:
    case "+":
        resposta = numero1 + numero2
    case "-":
        resposta = numero1 - numero2
    case "*":
        resposta = numero1 * numero2
    case "/":
        resposta = numero1 / numero2
        
print(f"o resultado é: {resposta}")
