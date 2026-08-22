from datetime import datetime

def calcular_dias(data):
    tempo = datetime.now()

    # formata a data em dd/mm/aaaa
    datetime.strptime(data, "%d/%m/%Y")

    dia = (tempo.day - int(data[:2]))
    mes_em_dias = 30 * (tempo.month - int(data[3:5]))
    ano_em_dias = 360 * (tempo.year - int(data[6:]))
    return dia + mes_em_dias + ano_em_dias


def pessoaJuridica(nome_comercial, cnpj, data_empresa, rendimento_líquido):

    # converter data em dias
    data_em_dias_empresa = calcular_dias(data_empresa)

    # validar os 15 meses
    if(data_em_dias_empresa > 450):
        print(f"\nCartão liberado, limite disponível: {rendimento_líquido*0.4}")
        print(f"Nome Comercial: {nome_comercial}")
        print(f"CNPJ: {cnpj}")
        print(f"Data de Criação: {data_empresa}")
        print(f"Faturamento líquido: R$ {rendimento_líquido}", end="\n\n")
    else:
        print("Não podemos liberar seu cartão. Tente novamente após 15 meses\n")

def pessoaFisica(nome, cpf, data_admissao, salario):
    data_em_dias = calcular_dias(data_admissao)

    # validar os 3 meses
    if(data_em_dias > 90):
        print(f"\nCartão liberado, limite disponível: {salario*0.4}")
        print(f"Nome: {nome}")
        print(f"CPF: {cpf}")
        print(f"Data de admissão: {data_admissao}")
        print(f"Salario: R$ {salario}", end="\n\n")
    else:
        print("Não podemos liberar seu cartão. Tente novamente após 3 meses\n")

def main():

    while(True):
        print("\nDigite uma opção da lista:\n1 - Pessoa Física\n2 - Pessoa Jurídica\n0 - Sair")
        tipo_pessoa = int(input())
        
        match tipo_pessoa:
            case 0:
                print("Encerrando programa...")
                break
            case 1:
                nome = input("Digite seu nome completo: ")
                cpf = input("Digite seu CPF: ")
                data_admissao = input("Digite a data de admissão: ")
                salario = float(input("Digite seu salario: "))
        
                pessoaFisica(nome, cpf, data_admissao, salario)
                input("Aperte ENTER para continuar...")
            case 2:
                nome_comercial = input("Digite o nome comercial da empresa: ")
                cnpj = input("Digite seu CNPJ: ")
                data_empresa = input("Digite a data de criação da empresa: ")
                rendimento_líquido = float(input("Digite sua renda líquida: "))
        
                pessoaJuridica(nome_comercial, cnpj, data_empresa, rendimento_líquido)
                input("Aperte ENTER para continuar...")
            case _:
                print("Opção inválida, tente novamente")
                input("Aperte ENTER para continuar...")

main()