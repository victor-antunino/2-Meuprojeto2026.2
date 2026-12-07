from clinica2 import dados, pacientes, adm


def main():
    base = dados.carregar_dados()

    while True:
        print("\n===== CLÍNICA ODONTOLÓGICA — MENU =====")
        print("1 - Acessar como paciente")
        print("2 - Acessar como administrador")
        print("0 - Sair do sistema")

        opcao = input("\nDigite qual opção deseja: ")

        if opcao == "1":
            pacientes.menu_paciente(base)
        elif opcao == "2":
            adm.menu_adm(base)
        elif opcao == "0":
            dados.salvar_dados(base)
            print("Sistema de atendimento encerrado!.")
            break
        else:
            print("Opção inválida. Escolha 0, 1 ou 2.")

main()