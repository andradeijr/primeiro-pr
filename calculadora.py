def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b

def main():
    print("=== Calculadora Simples ===")
    operacao = input("Digite a operação (+, -, *, /): ")
    a = float(input("Digite o primeiro numero: "))
    b = float(input("Digite o segundo numero: "))

    if operacao == "+":
        print(f"Resultado: {soma(a, b)}")
    elif operacao == "-":
        print(f"Resultado: {subtracao(a, b)}")
    elif operacao == "*":
        print(f"Resultado: {multiplicacao(a, b)}")
    elif operacao == "/":
        print(f"Resultado: {divisao(a, b)}")
    else:
        print("Operação inválida")

if __name__ == "__main__":
    main()
