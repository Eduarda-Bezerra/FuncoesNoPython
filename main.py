# def metrosParaCentimetros(metros = 0):
#   return metros * 100

# print(metrosParaCentimetros(int(input("Digite um número: "))))

# def potencia(base, expoente):
#   return base ** expoente

# print(potencia(int(input("Digite a base: ")), int(input("Digite o expoente: "))))

# def mostrarNome(nome):
#   return f"Bem-vindo {nome}!"

# print(mostrarNome(input("Digite seu nome:")))

# def verificaNumero(numero):
#   if numero % 2 == 0:
#     return f"{numero} é par!"
#   else:
#     return f"{numero} é ímpar"

# print(verificaNumero(int(input("Digite um número: "))))

# num = int(input("Digite um número:"))
# i = num 
# while(i >= 1):
#   fat *= i
#   i -= 1 
# print(f"{num}! = {fat}")

# def calculaFatorial(num):
#   if num == 1:
#     return 1 
#   return num * calculaFatorial(num - 1)

# print(calculaFatorial(int(input("Digite um número: "))))

#01
# def celsius_para_fahrenheit(c):
#   return (c * 9/5) + 32

# def fahrenheit_para_celsius(f):
#   return (f - 32) * 5/9

# def menu():
#   print("1 - Celsius para Fahrenheit")
#   print("2 - Fahrenheit para Celsius")
#   opcao = input("Escolha a opção: ")

#   if opcao == "1":
#       c = float(input("Digite a temperatura em Celsius: "))
#       print("Resultado:", celsius_para_fahrenheit(c))
#   elif opcao == "2":
#       f = float(input("Digite a temperatura em Fahrenheit: "))
#       print("Resultado:", fahrenheit_para_celsius(f))
#   else:
#       print("Opção inválida")

# menu()

# #02
# def soma(a, b, c):
#   return a + b + c

# def media(a, b, c):
#   return soma(a, b, c) / 3

# n1 = float(input("Digite o primeiro número: "))
# n2 = float(input("Digite o segundo número: "))
# n3 = float(input("Digite o terceiro número: "))

# print("Soma:", soma(n1, n2, n3))
# print("Média:", media(n1, n2, n3))

#03
# def maior(a, b, c):
#   return max(a, b, c)

# def menor(a, b, c):
#   return min(a, b, c)

# n1 = float(input("Digite o primeiro número: "))
# n2 = float(input("Digite o segundo número: "))
# n3 = float(input("Digite o terceiro número: "))

# print("Maior:", maior(n1, n2, n3))
# print("Menor:", menor(n1, n2, n3))

#04
def verifica_numero(n):
    if n > 0:
        return 'P'
    else:
        return 'N'

num = float(input("Digite um número: "))
print("Resultado:", verifica_numero(num))
#05
# def somaImposto(taxaImposto, custo):
#   return custo + (custo * taxaImposto / 100)

# custo = float(input("Digite o custo do produto: "))
# taxa = float(input("Digite a taxa de imposto (%): "))

# print("Valor com imposto:", somaImposto(taxa, custo))

#06
# def somar(a, b):
#   return a + b

# def subtrair(a, b):
#   return a - b

# def multiplicar(a, b):
#   return a * b

# def dividir(a, b):
#   if b != 0:
#       return a / b
#   else:
#       return "Erro: divisão por zero"

# def menu():
#   while True:
#       print("\n1 - Somar")
#       print("2 - Subtrair")
#       print("3 - Multiplicar")
#       print("4 - Dividir")
#       print("5 - Sair")

#       opcao = input("Escolha: ")

#       if opcao == "5":
#           break

#       n1 = float(input("Digite o primeiro número: "))
#       n2 = float(input("Digite o segundo número: "))

#       if opcao == "1":
#           print("Resultado:", somar(n1, n2))
#       elif opcao == "2":
#           print("Resultado:", subtrair(n1, n2))
#       elif opcao == "3":
#           print("Resultado:", multiplicar(n1, n2))
#       elif opcao == "4":
#           print("Resultado:", dividir(n1, n2))
#       else:
#           print("Opção inválida")

# menu() 

#07
# def tabuada(n, i=1):
#     if i > 10:
#         return
#     print(f"{n} x {i} = {n*i}")
#     tabuada(n, i + 1)

# num = int(input("Digite um número: "))
# tabuada(num) 

#08 
# import math

# def area_circulo(raio):
#     return math.pi * (raio ** 2)

# r = float(input("Digite o raio: "))
# print("Área:", area_circulo(r)) 

#09
# def classificar_media(media):
#     if media >= 7:
#         return "Aprovado"
#     elif 5 <= media <= 6.9:
#         return "Recuperação"
#     else:
#         return "Reprovado"

# m = float(input("Digite a média: "))
# print(classificar_media(m))

#10
# def area_retangulo(base, altura):
#     return base * altura

# b = float(input("Digite a base: "))
# h = float(input("Digite a altura: "))

# print("Área:", area_retangulo(b, h))