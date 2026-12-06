from clinica2 import dados


def ver_corpo_clinico(base):
    print("\n--- CORPO CLÍNICO ---")
    if len(base["dentistas"]) == 0:
        print("Nenhum dentista cadastrado no momento.")
    else:
        for i in range(len(base["dentistas"])):
            d = base["dentistas"][i]
            print("ID:", d["id"], "| Nome:", d["nome"], "| CRO:", d["cro"], "| Especialidade:", d["especialidade"])


def agendar_consulta(base, cpf_logado):
    print("\n--- AGENDAR CONSULTA ---")
    if len(base["dentistas"]) == 0:
        print("Não existem dentistas cadastrados.")
        return

    print("\nDentistas disponíveis:")
    for i in range(len(base["dentistas"])):
        d = base["dentistas"][i]
        print("ID:", d["id"], "| Nome:", d["nome"], "| Especialidade:", d["especialidade"])

    id_dentista = input("\nDigite o ID do dentista: ")
    dentista = dados.buscar_dentista_por_id(base, id_dentista)

    if dentista == None:
        print("Dentista não encontrado.")
        return

    data_valida = False
    dia = ""
    while data_valida == False:
        dia = input("\nDigite a data (Dia/Mês/Ano): ")
        if dados.validar_data(dia) == True:
            data_valida = True
        else:
            print("Data inválida. Use o formato DD/MM/AAAA (a partir de 2026).")

    horarios_livres = []
    for i in range(len(dados.HORARIOS)):
        horario = dados.HORARIOS[i]
        indisponivel = False
        for j in range(len(base["agendamentos"])):
            consulta = base["agendamentos"][j]
            if consulta["data"] == dia and consulta["horario"] == horario:
                if consulta["id_dentista"].lower() == dentista["id"].lower():
                    indisponivel = True
                    break
                elif consulta["cpf_paciente"] == cpf_logado:
                    indisponivel = True
                    break
        if indisponivel == False:
            horarios_livres.append(horario)

    print("\n--- HORÁRIOS DISPONÍVEIS ---")
    print("Dentista:", dentista["nome"], "| Data:", dia)

    if len(horarios_livres) == 0:
        print("Não existem horários disponíveis para esta data.")
        return

    for i in range(len(horarios_livres)):
        print("-", horarios_livres[i])

    horario_escolhido = input("\nEscolha um dos horários disponíveis: ")
    horario_valido = False
    for i in range(len(horarios_livres)):
        if horarios_livres[i] == horario_escolhido:
            horario_valido = True
            break

    if horario_valido == False:
        print("Horário inválido ou indisponível.")
        return

    novo_agendamento = {
        "cpf_paciente": cpf_logado,
        "id_dentista": dentista["id"],
        "data": dia,
        "horario": horario_escolhido
    }
    base["agendamentos"].append(novo_agendamento)
    dados.salvar_dados(base)

    print("\n--- CONSULTA AGENDADA COM SUCESSO ---")
    print("Dentista:", dentista["nome"], "| ID:", dentista["id"])
    print("Data:", dia, "| Horário:", horario_escolhido)

    emitir = input("\nDeseja gerar o comprovante em PDF agora? (S/N): ").lower()
    if emitir == "s":
        paciente = dados.buscar_paciente_por_cpf(base, cpf_logado)
        caminho = dados.gerar_comprovante_pdf(paciente, dentista, novo_agendamento)
        print("Comprovante salvo em:", caminho)


def listar_minhas_consultas(base, cpf_logado):
    print("\n--- MINHAS CONSULTAS ---")
    minhas = []
    for i in range(len(base["agendamentos"])):
        consulta = base["agendamentos"][i]
        if consulta["cpf_paciente"] == cpf_logado:
            minhas.append(consulta)

    if len(minhas) == 0:
        print("Você não tem consultas agendadas.")
        return minhas

    for i in range(len(minhas)):
        consulta = minhas[i]
        dentista = dados.buscar_dentista_por_id(base, consulta["id_dentista"])
        nome_dentista = "Não encontrado"
        if dentista != None:
            nome_dentista = dentista["nome"]
        print(str(i + 1) + " - Dentista:", nome_dentista, "| ID:", consulta["id_dentista"], "| Data:", consulta["data"], "| Horário:", consulta["horario"])

    return minhas


def cancelar_consulta(base, cpf_logado):
    print("\n--- CANCELAR CONSULTA ---")
    minhas = listar_minhas_consultas(base, cpf_logado)
    if len(minhas) == 0:
        return

    data_cancelar = input("\nDigite a data da consulta para cancelar (DD/MM/AAAA): ")
    horario_cancelar = input("Digite o horário da consulta para cancelar (HH:MM): ")

    indice = -1
    for i in range(len(base["agendamentos"])):
        c = base["agendamentos"][i]
        if c["cpf_paciente"] == cpf_logado and c["data"] == data_cancelar and c["horario"] == horario_cancelar:
            indice = i
            break

    if indice == -1:
        print("Nenhuma consulta encontrada com estes dados.")
        return

    confirmar = input("Deseja realmente cancelar a consulta? (S/N): ").lower()
    if confirmar == "s":
        base["agendamentos"].pop(indice)
        dados.salvar_dados(base)
        print("Consulta cancelada com sucesso.")
    else:
        print("Cancelamento não realizado.")


def gerar_comprovante_existente(base, cpf_logado):
    print("\n--- GERAR COMPROVANTE EM PDF ---")
    minhas = listar_minhas_consultas(base, cpf_logado)
    if len(minhas) == 0:
        return

    escolha = input("\nDigite o número da consulta para gerar o PDF: ")
    if dados.eh_numero(escolha) == False:
        print("Número inválido.")
        return

    indice = int(escolha) - 1
    if indice < 0 or indice >= len(minhas):
        print("Número fora da lista.")
        return

    consulta = minhas[indice]
    paciente = dados.buscar_paciente_por_cpf(base, cpf_logado)
    dentista = dados.buscar_dentista_por_id(base, consulta["id_dentista"])
    if dentista == None:
        dentista = {"id": consulta["id_dentista"], "nome": "Não encontrado", "cro": "-", "especialidade": "-"}

    caminho = dados.gerar_comprovante_pdf(paciente, dentista, consulta)
    print("Comprovante gerado com sucesso em:", caminho)


def atualizar_meus_dados(base, cpf_logado):
    paciente = dados.buscar_paciente_por_cpf(base, cpf_logado)
    print("\n--- ATUALIZAR MEUS DADOS ---")
    print("1 - Alterar telefone")
    print("2 - Alterar senha")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        novo_tel = input("Novo telefone: ")
        if novo_tel == "":
            print("Telefone não pode ficar vazio.")
        else:
            paciente["telefone"] = novo_tel
            dados.salvar_dados(base)
            print("Telefone atualizado com sucesso.")
    elif opcao == "2":
        nova_senha = input("Nova senha: ")
        if nova_senha == "":
            print("Senha não pode ficar vazia.")
        else:
            paciente["senha"] = nova_senha
            dados.salvar_dados(base)
            print("Senha atualizada com sucesso.")
    else:
        print("Opção inválida.")


def menu_paciente(base):
    print("\n===== ACESSO DO PACIENTE =====")
    cpf_valido = False
    cpf = ""
    while cpf_valido == False:
        cpf = input("\nInforme seu CPF (11 dígitos) ou digite 0 para voltar: ")
        if cpf == "0":
            return
        if dados.validar_cpf(cpf) == True:
            cpf_valido = True
        else:
            print("CPF inválido, ele deve ter 11 dígitos numéricos.")

    paciente = dados.buscar_paciente_por_cpf(base, cpf)
    cpf_logado = ""

    if paciente != None:
        senha = input("Informe sua senha: ")
        if paciente["senha"] == senha:
            cpf_logado = cpf
            print("Bem-vindo(a),", paciente["nome"] + "!")
        else:
            print("Senha incorreta. Acesso negado.")
            return
    else:
        print("\nCPF não cadastrado.")
        cadastro = input("Deseja fazer autocadastro? (S/N): ").lower()
        if cadastro == "s" or cadastro == "sim":
            nome = input("Digite seu nome: ")
            senha = input("Crie uma senha: ")
            telefone = input("Digite seu telefone: ")

            if nome == "" or senha == "" or telefone == "":
                print("Cadastro cancelado, todos os campos precisam ser preenchidos.")
                return

            novo_paciente = {
                "nome": nome,
                "cpf": cpf,
                "senha": senha,
                "telefone": telefone,
                "observacoes": "",
                "alergias": ""
            }
            base["pacientes"].append(novo_paciente)
            dados.salvar_dados(base)
            cpf_logado = cpf
            print("Cadastro realizado com sucesso! Bem-vindo(a),", nome + "!")
        else:
            return

    while cpf_logado != "":
        print("\n--- MENU DO PACIENTE ---")
        print("1 - Ver o corpo clínico")
        print("2 - Agendar sua consulta")
        print("3 - Visualizar minhas consultas")
        print("4 - Cancelar consulta")
        print("5 - Gerar comprovante em PDF")
        print("6 - Atualizar meus dados")
        print("0 - Voltar para o menu principal")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            ver_corpo_clinico(base)
        elif opcao == "2":
            agendar_consulta(base, cpf_logado)
        elif opcao == "3":
            listar_minhas_consultas(base, cpf_logado)
        elif opcao == "4":
            cancelar_consulta(base, cpf_logado)
        elif opcao == "5":
            gerar_comprovante_existente(base, cpf_logado)
        elif opcao == "6":
            atualizar_meus_dados(base, cpf_logado)
        elif opcao == "0":
            print("Saindo da área do paciente...")
            cpf_logado = ""
            break
        else:
            print("Opção inválida. Escolha entre 0 e 6.")