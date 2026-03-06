def somar (a, b):
    print(a + b)
def subtrair (a, b):
    print(a - b)
def dividir (a, b):
    print(a / b)
def multiplicar (a, b):
    print (a * b)
def exponenciar (a, b):
    print (a**b)

num1 = float(input("digite o primeiro número: "))
num2 = float(input("digite o segundo número: "))
print("\nEscolha a operação: ")
print("1 - soma(+)")
print("2  - subtração(-)")
print("3 - divisão(/)")
print("4 - multiprlicação(*)")
print("5 - exponenciação(**)")

opcao = input("\nDigite o número da opcao desejada: ")
if opcao == '1':
    print(f"resultado: {somar(num1, num2)}")
elif opcao == '2':
    print(f"resultado: {subtrair(num1, num2)}")
elif opcao == '3':
    print(f"resultado: {dividir(num1, num2)}")
elif opcao == '4':
    print(f"resultado: {multiplicar(num1, num2)}")
elif opcao == '5':
    print(f"resultado: {exponenciar(num1, num2)}")
else: opcao == KeyError
