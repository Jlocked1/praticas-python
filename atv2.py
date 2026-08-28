# Programa simples de detetive


def verificaPerguntas(flag):
    if(flag == 2):
        print("Suspeita")
    elif(flag == 3 or flag == 4):
        print("Cúmplice")
    elif(flag == 5):
        print("Assasino")
    else:
        print("Inocente")


def main():

    flag = 0

    perguntas = ["Telefonou para a vítma?",
                "Esteve no local do crime?", 
                "Mora perto da vítma?", 
                "Devia para a vítma?", 
                "Já trabalhou com a vítma?"]

    for i in perguntas:
        print(i, end=' ')
        resposta = input("(Sim/Não)\n").lower()

        while(resposta != 0):

            match resposta:
                case "sim":
                    flag += 1
                    break
                case _:
                    print("Opção inválida! Tente novamente")

    verificaPerguntas(flag)

main()