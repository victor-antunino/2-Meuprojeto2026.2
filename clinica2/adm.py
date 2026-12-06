from clinica2 import dados


def gestao_dentistas(base):
    while True:
        print("\n===== GESTÃO DE DENTISTAS =====")
        print("1 - Cadastrar dentista")
        print("2 - Listar dentistas")
        print("3 - Buscar dentista por ID")
        print("4 - Atualizar dentista")
        print("5 - Excluir dentista")
        print("0 - Voltar")
        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            codigo = input("ID do dentista: ")
            if codigo == "":
                print("O ID não pode ficar vazio.")
            elif dados.buscar_dentista_por_id(base, codigo) != None:
                print("Já existe um dentista com esse ID.")
            else:
                nome = input("Nome do dentista: ")
                cro = input("CRO do dentista: ")
                especialidade = input("Especialidade do dentista: ")

                cro_existe = False
                for i in range(len(base["dentistas"])):
                    if base["dentistas"][i]["cro"] == cro:
                        cro_existe = True
                        break

                if nome == "" or cro == "" or especialidade == "":
                    print("Todos os campos devem ser preenchidos.")
                elif cro_existe == True:
                    print("Já existe um dentista com esse CRO.")
                else:
                    base["dentistas"].append({
                        "id": codigo,
                        "nome": nome,
                        "cro": cro,
                        "especialidade": especialidade
                    })
                    dados.salvar_dados(base)
                    print("Dentista cadastrado com sucesso.")

        elif opcao == "2":
            if len(base["dentistas"]) == 0:
                print("Nenhum dentista cadastrado.")
            else:
                for i in range(len(base["dentistas"])):
                    d = base["dentistas"][i]
                    print("\nID:", d["id"], "| Nome:", d["nome"], "| CRO:", d["cro"], "| Especialidade:", d["especialidade"])

        elif opcao == "3":
            codigo = input("Buscar pelo ID: ")
            d = dados.buscar_dentista_por_id(base, codigo)
            if d == None:
                print("Dentista não encontrado.")
            else:
                print("\nID:", d["id"], "| Nome:", d["nome"], "| CRO:", d["cro"], "| Especialidade:", d["especialidade"])

        elif opcao == "4":
            codigo = input("ID do dentista para atualizar: ")
            d = dados.buscar_dentista_por_id(base, codigo)
            if d == None:
                print("Dentista não encontrado.")
            else:
                print("1 - Alterar nome\n2 - Alterar CRO\n3 - Alterar especialidade")
                campo = input("Escolha uma opção: ")

                if campo == "1":
                    novo = input("Novo nome: ")
                    if novo == "":
                        print("Nome não pode ficar vazio.")
                    else:
                        d["nome"] = novo
                        dados.salvar_dados(base)
                        print("Nome atualizado!")
                elif campo == "2":
                    novo = input("Novo CRO: ")
                    existe = False
                    for i in range(len(base["dentistas"])):
                        outro = base["dentistas"][i]
                        if outro["id"] != d["id"] and outro["cro"] == novo:
                            existe = True
                            break
                    if novo == "" or existe == True:
                        print("CRO vazio ou já cadastrado.")
                    else:
                        d["cro"] = novo
                        dados.salvar_dados(base)
                        print("CRO atualizado!")
                elif campo == "3":
                    novo = input("Nova especialidade: ")
                    if novo == "":
                        print("Especialidade não pode ficar vazia.")
                    else:
                        d["especialidade"] = novo
                        dados.salvar_dados(base)
                        print("Especialidade atualizada!")
                else:
                    print("Opção inválida.")

        elif opcao == "5":
            codigo = input("ID do dentista para remover: ")
            indice = -1
            for i in range(len(base["dentistas"])):
                if base["dentistas"][i]["id"].lower() == codigo.lower():
                    indice = i
                    break

            if indice == -1:
                print("Dentista não encontrado.")
            else:
                id_real = base["dentistas"][indice]["id"]
                tem_consulta = False
                for i in range(len(base["agendamentos"])):
                    if base["agendamentos"][i]["id_dentista"].lower() == id_real.lower():
                        tem_consulta = True
                        break

                if tem_consulta == True:
                    print("Não pode remover: o dentista possui consultas agendadas.")
                else:
                    confirmar = input("Confirmar remoção? (S/N): ").lower()
                    if confirmar == "s":
                        base["dentistas"].pop(indice)
                        for i in range(len(base["consultorios"])):
                            sala = base["consultorios"][i]
                            for j in range(len(sala["dentistas"])):
                                if sala["dentistas"][j].lower() == id_real.lower():
                                    sala["dentistas"].pop(j)
                                    break
                        dados.salvar_dados(base)
                        print("Dentista removido.")
                    else:
                        print("Remoção cancelada.")

        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def gestao_consultorios(base):
    while True:
        print("\n===== GESTÃO DE CONSULTÓRIOS =====")
        print("1 - Cadastrar sala")
        print("2 - Listar salas e dentistas vinculados")
        print("3 - Vincular dentista a uma sala")
        print("4 - Desvincular dentista de uma sala")
        print("0 - Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            sala_nome = input("Nome da sala: ")
            existe = False
            for i in range(len(base["consultorios"])):
                if base["consultorios"][i]["nome"].lower() == sala_nome.lower():
                    existe = True
                    break

            if sala_nome == "" or existe == True:
                print("Sala vazia ou já cadastrada.")
            else:
                base["consultorios"].append({"nome": sala_nome, "dentistas": []})
                dados.salvar_dados(base)
                print("Sala cadastrada.")

        elif opcao == "2":
            if len(base["consultorios"]) == 0:
                print("Nenhuma sala cadastrada.")
            else:
                for i in range(len(base["consultorios"])):
                    sala = base["consultorios"][i]
                    print("\nSala:", sala["nome"])
                    if len(sala["dentistas"]) == 0:
                        print("  Nenhum dentista vinculado.")
                    else:
                        for j in range(len(sala["dentistas"])):
                            codigo = sala["dentistas"][j]
                            d = dados.buscar_dentista_por_id(base, codigo)
                            nome_d = "Não encontrado"
                            if d != None:
                                nome_d = d["nome"]
                            print("  ID:", codigo, "| Nome:", nome_d)

        elif opcao == "3":
            sala_nome = input("Nome da sala: ")
            indice_sala = -1
            for i in range(len(base["consultorios"])):
                if base["consultorios"][i]["nome"].lower() == sala_nome.lower():
                    indice_sala = i
                    break

            if indice_sala == -1:
                print("Sala não encontrada.")
            else:
                codigo = input("ID do dentista: ")
                d = dados.buscar_dentista_por_id(base, codigo)
                if d == None:
                    print("Dentista não encontrado.")
                else:
                    ja_vinculado = False
                    lista_dentistas = base["consultorios"][indice_sala]["dentistas"]
                    for i in range(len(lista_dentistas)):
                        if lista_dentistas[i].lower() == d["id"].lower():
                            ja_vinculado = True
                            break

                    if ja_vinculado == True:
                        print("Esse dentista já está vinculado a esta sala.")
                    else:
                        lista_dentistas.append(d["id"])
                        dados.salvar_dados(base)
                        print("Dentista vinculado à sala.")

        elif opcao == "4":
            sala_nome = input("Nome da sala: ")
            indice_sala = -1
            for i in range(len(base["consultorios"])):
                if base["consultorios"][i]["nome"].lower() == sala_nome.lower():
                    indice_sala = i
                    break

            if indice_sala == -1:
                print("Sala não encontrada.")
            else:
                codigo = input("ID do dentista para desvincular: ")
                lista_dentistas = base["consultorios"][indice_sala]["dentistas"]
                indice_vinculo = -1
                for i in range(len(lista_dentistas)):
                    if lista_dentistas[i].lower() == codigo.lower():
                        indice_vinculo = i
                        break

                if indice_vinculo == -1:
                    print("O dentista não está vinculado a esta sala.")
                else:
                    lista_dentistas.pop(indice_vinculo)
                    dados.salvar_dados(base)
                    print("Vínculo removido.")

        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def gestao_pacientes(base):
    while True:
        print("\n===== GESTÃO DE PACIENTES =====")
        print("1 - Cadastrar paciente")
        print("2 - Listar pacientes")
        print("3 - Buscar por nome ou CPF")
        print("4 - Atualizar paciente")
        print("5 - Registrar observações / alergias")
        print("6 - Remover paciente")
        print("0 - Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            cpf = input("CPF (11 dígitos): ")
            senha = input("Senha: ")
            telefone = input("Telefone: ")

            if nome == "" or senha == "" or telefone == "":
                print("Todos os campos devem ser preenchidos.")
            elif dados.validar_cpf(cpf) == False:
                print("CPF precisa ter exatamente 11 dígitos numéricos.")
            elif dados.buscar_paciente_por_cpf(base, cpf) != None:
                print("Esse CPF já está cadastrado.")
            else:
                base["pacientes"].append({
                    "nome": nome,
                    "cpf": cpf,
                    "senha": senha,
                    "telefone": telefone,
                    "observacoes": "",
                    "alergias": ""
                })
                dados.salvar_dados(base)
                print("Paciente cadastrado.")

        elif opcao == "2":
            if len(base["pacientes"]) == 0:
                print("Nenhum paciente cadastrado.")
            else:
                for i in range(len(base["pacientes"])):
                    p = base["pacientes"][i]
                    print("\nNome:", p["nome"], "| CPF:", p["cpf"], "| Telefone:", p["telefone"])
                    print("Observações:", p["observacoes"], "| Alergias:", p["alergias"])

        elif opcao == "3":
            busca = input("Informe nome ou CPF: ").lower()
            encontrou = False
            for i in range(len(base["pacientes"])):
                p = base["pacientes"][i]
                if busca in p["nome"].lower() or p["cpf"] == busca:
                    encontrou = True
                    print("\nNome:", p["nome"], "| CPF:", p["cpf"], "| Telefone:", p["telefone"])
                    print("Observações:", p["observacoes"], "| Alergias:", p["alergias"])
            if encontrou == False:
                print("Paciente não encontrado.")

        elif opcao == "4":
            cpf = input("CPF do paciente para atualizar: ")
            p = dados.buscar_paciente_por_cpf(base, cpf)
            if p == None:
                print("Paciente não encontrado.")
            else:
                print("1 - Alterar nome\n2 - Alterar CPF\n3 - Alterar senha\n4 - Alterar telefone")
                campo = input("Escolha uma opção: ")
                if campo == "1":
                    novo = input("Novo nome: ")
                    if novo != "":
                        p["nome"] = novo
                        dados.salvar_dados(base)
                        print("Nome atualizado.")
                elif campo == "2":
                    novo = input("Novo CPF: ")
                    if dados.validar_cpf(novo) == False or dados.buscar_paciente_por_cpf(base, novo) != None:
                        print("CPF inválido ou já cadastrado.")
                    else:
                        for i in range(len(base["agendamentos"])):
                            if base["agendamentos"][i]["cpf_paciente"] == cpf:
                                base["agendamentos"][i]["cpf_paciente"] = novo
                        p["cpf"] = novo
                        dados.salvar_dados(base)
                        print("CPF atualizado (inclusive nas consultas).")
                elif campo == "3":
                    novo = input("Nova senha: ")
                    if novo != "":
                        p["senha"] = novo
                        dados.salvar_dados(base)
                        print("Senha atualizada.")
                elif campo == "4":
                    novo = input("Novo telefone: ")
                    if novo != "":
                        p["telefone"] = novo
                        dados.salvar_dados(base)
                        print("Telefone atualizado.")
                else:
                    print("Opção inválida.")

        elif opcao == "5":
            cpf = input("CPF do paciente: ")
            p = dados.buscar_paciente_por_cpf(base, cpf)
            if p == None:
                print("Paciente não encontrado.")
            else:
                print("1 - Observações\n2 - Alergias")
                campo = input("Escolha uma opção: ")
                if campo == "1":
                    p["observacoes"] = input("Nova observação: ")
                    dados.salvar_dados(base)
                    print("Observação atualizada.")
                elif campo == "2":
                    p["alergias"] = input("Nova alergia: ")
                    dados.salvar_dados(base)
                    print("Alergia atualizada.")
                else:
                    print("Opção inválida.")

        elif opcao == "6":
            cpf = input("CPF do paciente para remover: ")
            indice = -1
            for i in range(len(base["pacientes"])):
                if base["pacientes"][i]["cpf"] == cpf:
                    indice = i
                    break

            if indice == -1:
                print("Paciente não encontrado.")
            else:
                tem_consulta = False
                for i in range(len(base["agendamentos"])):
                    if base["agendamentos"][i]["cpf_paciente"] == cpf:
                        tem_consulta = True
                        break
                if tem_consulta == True:
                    print("Não pode remover paciente com consultas marcadas.")
                else:
                    confirmar = input("Confirmar remoção? (S/N): ").lower()
                    if confirmar == "s":
                        base["pacientes"].pop(indice)
                        dados.salvar_dados(base)
                        print("Paciente removido.")
                    else:
                        print("Remoção cancelada.")

        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def agenda_geral(base):
    while True:
        print("\n===== AGENDA GERAL =====")
        print("1 - Visualizar todas as consultas")
        print("2 - Filtrar por dentista")
        print("3 - Filtrar por data")
        print("4 - Cancelar consulta de qualquer paciente")
        print("0 - Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            if len(base["agendamentos"]) == 0:
                print("Não há consultas na agenda.")
            else:
                for i in range(len(base["agendamentos"])):
                    consulta = base["agendamentos"][i]
                    p = dados.buscar_paciente_por_cpf(base, consulta["cpf_paciente"])
                    d = dados.buscar_dentista_por_id(base, consulta["id_dentista"])

                    nome_p = "Não encontrado"
                    if p != None:
                        nome_p = p["nome"]

                    nome_d = "Não encontrado"
                    if d != None:
                        nome_d = d["nome"]

                    print("\nNúmero:", i + 1)
                    print("Paciente:", nome_p, "| CPF:", consulta["cpf_paciente"])
                    print("Dentista:", nome_d, "| ID:", consulta["id_dentista"])
                    print("Data:", consulta["data"], "| Horário:", consulta["horario"])

        elif opcao == "2":
            codigo = input("ID do dentista: ")
            encontrou = False
            for i in range(len(base["agendamentos"])):
                consulta = base["agendamentos"][i]
                if consulta["id_dentista"].lower() == codigo.lower():
                    encontrou = True
                    print("CPF:", consulta["cpf_paciente"], "| Data:", consulta["data"], "| Horário:", consulta["horario"])
            if encontrou == False:
                print("Não existem consultas desse dentista.")

        elif opcao == "3":
            data = input("Data para filtrar (DD/MM/AAAA): ")
            encontrou = False
            for i in range(len(base["agendamentos"])):
                consulta = base["agendamentos"][i]
                if consulta["data"] == data:
                    encontrou = True
                    print("CPF:", consulta["cpf_paciente"], "| Dentista ID:", consulta["id_dentista"], "| Horário:", consulta["horario"])
            if encontrou == False:
                print("Não existem consultas nessa data.")

        elif opcao == "4":
            if len(base["agendamentos"]) == 0:
                print("Não há consultas para cancelar.")
            else:
                for i in range(len(base["agendamentos"])):
                    consulta = base["agendamentos"][i]
                    print(str(i + 1) + " - CPF:", consulta["cpf_paciente"], "| Dentista:", consulta["id_dentista"], "| Data:", consulta["data"], "| Horário:", consulta["horario"])

                numero = input("Número da consulta para cancelar: ")
                if dados.eh_numero(numero) == False:
                    print("Número inválido.")
                else:
                    indice = int(numero) - 1
                    if indice < 0 or indice >= len(base["agendamentos"]):
                        print("Número inválido.")
                    else:
                        confirmar = input("Confirmar cancelamento? (S/N): ").lower()
                        if confirmar == "s":
                            base["agendamentos"].pop(indice)
                            dados.salvar_dados(base)
                            print("Consulta cancelada pela secretaria.")
                        else:
                            print("Cancelamento desistido.")

        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def resumo_e_relatorio(base):
    print("\n===== RESUMO DA CLÍNICA =====")
    print("Total de dentistas:", len(base["dentistas"]))
    print("Total de consultórios:", len(base["consultorios"]))
    print("Total de pacientes:", len(base["pacientes"]))
    print("Total de consultas agendadas:", len(base["agendamentos"]))

    gerar = input("\nDeseja gerar o relatório geral em PDF? (S/N): ").lower()
    if gerar == "s":
        caminho = dados.gerar_relatorio_geral_pdf(base)
        print("Relatório salvo em:", caminho)


def menu_adm(base):
    print("\n======= LOGIN ADMINISTRADOR =======")
    login = input("Digite seu login: ")
    senha = input("Digite sua senha: ")

    adm_logado = False
    for i in range(len(base["adms"])):
        adm = base["adms"][i]
        if adm["login"] == login and adm["senha"] == senha and adm["ativo"] == True:
            adm_logado = True
            break

    if adm_logado == False:
        print("\nLogin ou senha incorretos, tente novamente.")
        return

    print("\nBem-vindo ao menu do administrador!")
    while adm_logado == True:
        print("\n===== MENU ADMINISTRATIVO =====")
        print("1 - Gestão de dentistas")
        print("2 - Gestão de consultórios")
        print("3 - Gestão de pacientes")
        print("4 - Agenda geral")
        print("5 - Resumo da clínica e relatório em PDF")
        print("0 - Sair do menu administrativo")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            gestao_dentistas(base)
        elif opcao == "2":
            gestao_consultorios(base)
        elif opcao == "3":
            gestao_pacientes(base)
        elif opcao == "4":
            agenda_geral(base)
        elif opcao == "5":
            resumo_e_relatorio(base)
        elif opcao == "0":
            adm_logado = False
            print("Saindo da administração...")
        else:
            print("Opção inválida.")