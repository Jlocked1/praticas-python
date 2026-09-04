# Sistema de Cadastro de Alunos

def inicializarDadosEmMemoria():
    dicionario = {}
    return dicionario

def cadastroAluno(dicio):
    nome = input("Digite o nome do aluno: ").lower()
    dicio[nome] = [None, None, None]
    print("Aluno cadastrado!")
    print()
    return None

def lancarNotasAlunos(dicio):
    localizarNome = input("Digite o nome do aluno: ").lower()

    # usei for, mas aí descobri esse jeito mais fácil
    if localizarNome in dicio:
        nota1 = float(input("Digite a primeira nota: "))
        nota2 = float(input("Digite a segunda nota: "))
        media = (nota1+nota2)/2
        
        dicio[localizarNome] = [nota1, nota2, media]
        print("Notas lançadas com sucesso!", end="\n\n")
        return None

    print("Nome não cadastrado")

    return None

def listarTodosAlunos(dicio):
    for c, v in dicio.items():
        if v[0] is None:
            situacao = "Sem notas lançadas!"
        elif v[2] >= 6:
            situacao = "Aprovado"
        else:
            situacao = "Reprovado"
        
        print(f"Nome: {c} | Nota 1: {v[0]} | Nota 2: {v[1]} | Média: {v[2]} | Situação: {situacao}")
        print()
    return None

def buscarUmAluno(dicio):
    nomeAlunoBuscar = input("Digite o nome do aluno: ").lower()
    if nomeAlunoBuscar not in dicio:
        print("Aluno não encontrado!")
        return None

    if dicio[nomeAlunoBuscar][0] is None:
        situacao = "Sem notas lançadas!"
    elif dicio[nomeAlunoBuscar][2] >= 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"
    
    print(f"Nome: {nomeAlunoBuscar} | Nota 1: {dicio[nomeAlunoBuscar][0]} | Nota 2: {dicio[nomeAlunoBuscar][1]} | Média: {dicio[nomeAlunoBuscar][2]} | Situação: {situacao}")
    print()
    
    return None

def calcularMediaTurma(dicio):
    somaDasMedias = 0
    total = 0

    for c, v in dicio.items():
        if v[0] is not None:
            somaDasMedias += v[2]
            total += 1

    mediaDaTurma = float(somaDasMedias / total)

    print(f"A média geral da turma eh: {mediaDaTurma}")
    
    return None

def main():
    dados = inicializarDadosEmMemoria()
    while True:
        print("===== SISTEMA DE ALUNOS =====")
        print("1 - Cadastrar aluno")
        print("2 - Lançar notas")
        print("3 - Listar todos os alunos")
        print("4 - Buscar aluno por nome")
        print("5 - Calcular média da turma")
        print("0 - Sair")
        print("==============================")

        opcao = int(input("Escolha uma opção: "))
        print()

        match opcao:
            case 0:
                print("Encerrando programa...")
                break
            case 1:
                cadastroAluno(dados)
                input("Digite qualquer tecla para continuar...")
                continue
            case 2:
                lancarNotasAlunos(dados)
                input("Digite qualquer tecla para continuar...")
                continue
            case 3:
                listarTodosAlunos(dados)
                input("Digite qualquer tecla para continuar...")
                continue
            case 4:
                buscarUmAluno(dados)
                input("Digite qualquer tecla para continuar...")
                continue
            case 5:
                calcularMediaTurma(dados)
                input("Digite qualquer tecla para continuar...")
                continue
            case _:
                print("Opção inválida.", end="\n\n")
                input("Digite qualquer tecla para continuar...")
                continue
    return None

main()