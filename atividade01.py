#01
def MetrosMilimetros ():
    metros = 0
    metros = float(input("Digite um valor em metros: "))
    milimetros = metros * 1000
    print(f"O valor digitado {metros} corresponde a {milimetros} milimetros.")


#02 
def TotalSegundos ():
    dias = float(input("Digite o total de dias que deseja converter para segundos: "))
    horas = float(input ("Agora, digite o total de horas que vamos converter para segundos: "))
    minutos = float (input("Digite o total de minutos para convertemos para segundos: "))
    segundos = float (input ("Por fim, digite o total de segundos para somar ao resultado total: "))

    dias *= 86400
    horas *= 3600
    minutos *= 60

    total = dias + horas + minutos + segundos

    print(f"De acordo com o calculo, o total de segundos, com base no que voce digitou, é: {total}")


#03  
def SalarioAumento ():
    print("Bem-vindo ao polo da Carteira de Trabalho, iremos aumentar seu salário de acordo com a porcentagem recomendada pelo seu CHEFE. ")
    salario_antes = float(input ("Por favor, digite o valor do seu salario atual: "))
    porcentagem = float(input ("Agora, digite a porcentagem que devemos aumentar seu salario: "))
    
    salario = salario_antes * (1 + (porcentagem/100))

    print(f"Pronto, seu salario foi reajustado, o seu salario antigo era de: {salario_antes}")
    print(f"Agora, adicionando {porcentagem}%, seu novo salario é: {salario}")


#04 
def MercadoriaDesconto ():
    preco = float(input("Bem-vindo, estocador, digite o valor do preço do produto: "))
    desconto = float (input("Agora digite o desconto, em porcentagem, que vamos aplicar nesse produto: "))

    precoNovo = preco - (preco * desconto/100)
    print (f"O preco antigo era: {preco}, agora, aplicando o desconto de {desconto}% ficou: {precoNovo}")
    


#05 
def Km ():
    km = float(input())
    dias = int(input())
    total = dias * 60 + km * 0.15
    print("O valor total a pagar é:", total)


#06 

def Fumante ():
    cigarros_dia = int(input())
    anos = int(input())
    total_cigarros = cigarros_dia * 365 * anos
    minutos = total_cigarros * 10
    dias_perdidos = minutos / 1440
    print("A quantidade de dias de vida perdidos é:", dias_perdidos)

#07

def Velocidade ():
    velocidade = float(input())
    if velocidade > 80:
        multa = (velocidade - 80) * 5
        print("Você foi multado")
        print("O valor da multa é:", multa)
    else:
        print("Velocidade dentro do limite")

#08

def imprimirNumeros ():
    a = float(input())
    b = float(input())
    c = float(input())
    print("O maior número é:", max(a, b, c))
    print("O menor número é:", min(a, b, c))

#09
def operacaoNumeros ():
    x = float(input())
    y = float(input())
    operacao = input()
    if operacao == "+":
        resultado = x + y
    elif operacao == "-":
        resultado = x - y
    elif operacao == "*":
        resultado = x * y
    elif operacao == "/":
        resultado = x / y
    print("O resultado da operação é:", resultado)

#10
def emprestimoBancario (): 
    valor_casa = float(input())
    salario = float(input())
    anos = int(input())
    prestacao = valor_casa / (anos * 12)
    if prestacao <= salario * 0.3:
        print("Empréstimo aprovado")
    else:
        print("Empréstimo negado")
    print("O valor da prestação mensal é:", prestacao)


#testes:
imprimirNumeros()