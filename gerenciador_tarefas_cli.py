import unicodedata  # Normaliza acentos.

lista_tarefas = []
proximo_id = 1


def normalizar_texto(texto: str) -> str:
    """Normaliza texto: minusculas, sem acentos e sem espacos extras."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def normalizar_status(texto: str) -> str:
    """Normaliza status reutilizando a funcao de texto."""
    return normalizar_texto(texto)


def mostrar_menu():
    """Exibe o menu principal de opcoes."""
    print("\n[1] Adicionar tarefa")
    print("[2] Listar tarefas")
    print("[3] Buscar tarefas por titulo")
    print("[4] Filtrar tarefas por titulo")
    print("[5] Atualizar status de uma tarefa")
    print("[6] Remover tarefa")
    print("[0] Sair")


def adiconar_tarefas(titulo, status):
    """Cria tarefa com ID sequencial e adiciona na lista."""
    global proximo_id

    status_normalizado = normalizar_status(status)
    if status_normalizado not in ("pendente", "concluido"):
        print("Erro! Status invalido. Digite 'pendente' ou 'concluido'.")
        return

    nova_tarefa = {
        "id": proximo_id,
        "titulo": titulo.strip().title(),
        "status": status_normalizado,
    }
    lista_tarefas.append(nova_tarefa)
    proximo_id += 1
    print(f"Tarefa '{nova_tarefa['titulo']}' adicionada com o ID: {nova_tarefa['id']}")


def buscar_por_titulo():
    """Busca tarefas por parte do titulo (case/acento-insensivel)."""
    termo = input("Digite parte do titulo da tarefa: ").strip()
    if not termo:
        print("Erro! Digite ao menos um caractere para buscar.")
        return

    termo_normalizado = normalizar_texto(termo)
    encontrados = [
        t for t in lista_tarefas
        if termo_normalizado in normalizar_texto(t["titulo"])
    ]

    if not encontrados:
        print("Nenhuma tarefa encontrada para esse titulo.")
        return

    print("\n--- RESULTADO DA BUSCA ---")
    print("ID | STATUS | TITULO")
    print("-" * 30)
    for t in encontrados:
        status_exibicao = "✅" if t["status"] == "concluido" else "⏳"
        print(f"{t['id']:<2} | {status_exibicao} {t['status'].title():<9} | {t['titulo']}")
    print("-" * 30)


def filtrar_por_titulo():
    """Filtra tarefas por titulo exato (case/acento-insensivel)."""
    termo = input("Digite o titulo exato para filtrar: ").strip()
    if not termo:
        print("Erro! Digite um titulo para filtrar.")
        return

    termo_normalizado = normalizar_texto(termo)
    filtrados = [
        t for t in lista_tarefas
        if normalizar_texto(t["titulo"]) == termo_normalizado
    ]

    if not filtrados:
        print("Nenhuma tarefa encontrada com esse titulo.")
        return

    print("\n--- TAREFAS FILTRADAS ---")
    print("ID | STATUS | TITULO")
    print("-" * 30)
    for t in filtrados:
        status_exibicao = "✅" if t["status"] == "concluido" else "⏳"
        print(f"{t['id']:<2} | {status_exibicao} {t['status'].title():<9} | {t['titulo']}")
    print("-" * 30)


def listar_tarefas():
    """Lista todas as tarefas cadastradas."""
    if not lista_tarefas:
        print("Voce ainda nao adicionou nenhuma tarefa a lista!")
        return

    print("\n--- LISTA DE TAREFAS ---")
    print("ID | STATUS | TITULO")
    print("-" * 30)
    for t in lista_tarefas:
        status_exibicao = "✅" if t["status"] == "concluido" else "⏳"
        print(f"{t['id']:<2} | {status_exibicao} {t['status'].title():<9} | {t['titulo']}")
    print("-" * 30)


def atualizar_status():
    """Atualiza o status de uma tarefa pelo ID."""
    try:
        tarefa_id = int(input("Digite o ID da tarefa para atualizar: "))
    except ValueError:
        print("Erro! Digite apenas numeros para o ID.")
        return

    tarefa = next((t for t in lista_tarefas if t["id"] == tarefa_id), None)
    if not tarefa:
        print("Tarefa nao encontrada.")
        return

    novo_status = input("Novo status (pendente/concluido): ")
    novo_status_normalizado = normalizar_status(novo_status)
    if novo_status_normalizado not in ("pendente", "concluido"):
        print("Erro! Status invalido. Digite 'pendente' ou 'concluido'.")
        return

    tarefa["status"] = novo_status_normalizado
    print(f"Status da tarefa {tarefa_id} atualizado para {novo_status_normalizado}.")


def remover_tarefa():
    """Remove uma tarefa pelo ID."""
    try:
        tarefa_id = int(input("Digite o ID da tarefa para remover: "))
    except ValueError:
        print("Erro! Digite apenas numeros para o ID.")
        return

    for idx, tarefa in enumerate(lista_tarefas):
        if tarefa["id"] == tarefa_id:
            lista_tarefas.pop(idx)
            print(f"Tarefa {tarefa_id} removida.")
            return

    print("Tarefa nao encontrada.")


while True:
    mostrar_menu()

    try:
        opcao = int(input("Escolha uma das opcoes: "))
    except ValueError:
        print("Erro! Digite apenas o numero da opcao (Ex: 1, 2, 0).")
        continue

    if opcao == 0:
        print("Programa encerrado! Ate breve.")
        break

    elif opcao == 1:
        # Chama a funcao de adicionar tarefa [1]
        titulo = input("Digite o nome da tarefa: ").strip()
        while True:
            status = input("Digite o status da tarefa (Pendente/Concluido): ")
            status_normalizado = normalizar_status(status)
            if status_normalizado in ("pendente", "concluido"):
                adiconar_tarefas(titulo, status_normalizado)
                break
            else:
                print("Erro! Status invalido. Digite 'pendente' ou 'concluido'.")
    elif opcao == 2:
        # Chama a funcao de listar tarefas [2]
        listar_tarefas()
    elif opcao == 3:
        # Chama a funcao de buscar por titulo [3]
        buscar_por_titulo()
    elif opcao == 4:
        # Chama a funcao de filtrar por titulo [4]
        filtrar_por_titulo()
    elif opcao == 5:
        # Chama a funcao de atualizar status [5]
        atualizar_status()
    elif opcao == 6:
        # Chama a funcao de remover tarefa [6]
        remover_tarefa()
