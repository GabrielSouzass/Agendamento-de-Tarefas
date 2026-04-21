tarefas = []

def adicionar_tarefa():
    nome = input("Digite a tarefa: ")
    
    print("\nSelecione a prioridade:")
    print("1. Normal\n2. Atenção\n3. Urgência\n4. Emergência")
    opcao = input("Opção: ")
    
    prioridades = {
        "1": "Normal",
        "2": "Atenção",
        "3": "Urgência",
        "4": "Emergência"
    }
    
    prioridade = prioridades.get(opcao, "Normal")
    tarefas.append({"nome": nome, "prioridade": prioridade})
    print(f'Tarefa "{nome}" adicionada com prioridade {prioridade}!')

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa adicionada!")
        return
    print("\n--- Lista de Tarefas ---")
    for i, tarefa in enumerate(tarefas, 1):
        print(f'{i}. {tarefa["nome"]} - [{tarefa["prioridade"]}]')

# Loop principal
while True:
    print("\n1. Adicionar Tarefa\n2. Listar Tarefas\n3. Sair")
    opcao = input("Escolha a opção desejada: ")
    
    if opcao == "1":
        adicionar_tarefa()
    elif opcao == "2":
        listar_tarefas()
    elif opcao == "3":
        break
    else:
        print("Opção inválida!")