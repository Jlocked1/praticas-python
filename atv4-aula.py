# Faça um programa que leia um nome e média de um aluno, 
# guardando também a situação em um dicionário. 
# No final, mostre o conteúdo dela.

def main():

    dicio = {}
    nome = input("Digite seu nome: ")
    media = float(input("Digite sua média: "))

    dicio["nome"] = nome
    dicio["media"] = media

    if(dicio["media"] >= 7):
        print("Aprovado")
    elif(dicio["media"] > 5 and dicio["media"] <= 7):
        print("Recuperação")
    else:
        print("Reprovado")

    print(dicio)

main()