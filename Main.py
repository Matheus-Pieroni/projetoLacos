#Eu quero que o usuario insira dois numeros, o primeiro é a quantidade de vezes que ele quer multiplicar, e o segundo o numero a ser multiplicado.
class Multiplicadora:

    def multiplicare(self, numVez, numNum):
        resultado = 0
        for i in range(numVez):
            resultado = numNum * (i + 1)
            print(f"{numNum} x {i + 1} = {resultado}")

    def __init__(self, numVez, numNum):
        self.numNum = numNum
        self.numVez = numVez
        self.multiplicare(numVez, numNum)

numNumero = int(input("Digite o numero a ser multiplicado: "))
numVezes = int(input("Digite a quantidade de vezes que deseja multiplicar: "))

Multiplicadora(numVezes, numNumero)