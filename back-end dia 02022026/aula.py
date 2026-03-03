projetos = []

while True:
    print("Menu")
    print("1 - Criar projeto")
    print("2 - Listar projetos")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome do projeto: ")
        descricao = input("Descricao: ")
        status = input("Status: ")

        projeto = {
            "nome": nome,
            "descricao": descricao,
            "status": status,
            "tarefas": [],
            "membros": []
        }
        projetos.append(projeto)
        print("Projeto criado com sucesso")

    elif opcao == "2":
        if len(projetos) == 0:
            print("Nenhum projeto cadastrado")
        else:
            for i in range(len(projetos)):
                print("projeto",i + 1)
                print("Nome: ", projetos[i]["nome"])
                print("Descrição: ", projetos[i]["descricao"])
                print("Status: ", projetos[i]["status"])

    elif opcao == "3":
        print("Encerrando...")
        break
    else:
        print("Opção invalida") 