eventos = [] 

def cadastrar_evento():
    nome = input("Nome do evento: ")
    data = input("Data do evento (dd/mm/aaaa): ")
    total_assentos = int(input("Número total de assentos: "))
    
    fileiras = 5
    colunas = total_assentos // fileiras
    assentos = [["L" for _ in range(colunas)] for _ in range(fileiras)]
    
    evento = {
        "nome": nome,
        "data": data,
        "total_assentos": total_assentos,
        "assentos": assentos,
        "vendidos": 0,
        "valor_ingresso": float(input("Preço do ingresso: R$"))
    }
    eventos.append(evento)
    print(f"Evento '{nome}' cadastrado com sucesso!\n")

def listar_eventos():
    if not eventos:
        print("Nenhum evento cadastrado.\n")
        return
    for i, evento in enumerate(eventos):
        print(f"{i+1}. {evento['nome']} - {evento['data']} - Assentos disponíveis: {evento['total_assentos'] - evento['vendidos']}")
    print()

def vender_ingresso():
    listar_eventos()
    if not eventos:
        return
    escolha = int(input("Escolha o número do evento para vender ingresso: ")) - 1

    if 0 <= escolha < len(eventos):
        evento = eventos[escolha]
        assentos = evento["assentos"]
        
        print("Mapa de assentos (L = Livre, X = Ocupado):")
        for i, fileira in enumerate(assentos):
            print(f"F{i+1}: ", end="")
            for j, assento in enumerate(fileira):
                print(assento, end=" ")
            print()
        
        fileira = int(input("Escolha a fileira (1-5): ")) - 1
        coluna = int(input(f"Escolha o assento (1-{len(assentos[0])}): ")) - 1

        if assentos[fileira][coluna] == "L":
            assentos[fileira][coluna] = "X"
            evento["vendidos"] += 1
            print("Ingresso vendido com sucesso!\n")
        else:
            print("Assento já ocupado. Tente outro.\n")
    else:
        print("Evento inválido.\n")

def gerar_relatorio():
    total_faturado = 0
    print("\n===== RELATÓRIO DE FATURAMENTO =====")
    for evento in eventos:
        vendidos = evento["vendidos"]
        faturamento = vendidos * evento["valor_ingresso"]
        total_faturado += faturamento
        print(f"{evento['nome']} - Ingressos vendidos: {vendidos} - Faturamento: ${faturamento:.2f}")
    print(f"Faturamento TOTAL: ${total_faturado:.2f}\n")

def menu():
    while True:
        print("===== MENU =====")
        print("1. Cadastrar evento")
        print("2. Listar eventos")
        print("3. Vender ingresso")
        print("4. Gerar relatório de faturamento")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_evento()
        elif opcao == "2":
            listar_eventos()
        elif opcao == "3":
            vender_ingresso()
        elif opcao == "4":
            gerar_relatorio()
        elif opcao == "5":
            print("Saindo do sistema até logo!")
            break
        else:
            print("Erro, tente novamente\n")
menu()