import json
from reportlab.pdfgen import canvas

CAMINHO_JSON = "registros/clinica.json"
PASTA_COMPROVANTES = "comprovantes/"
HORARIOS = ("08:00", "09:00", "10:00", "11:00")

def dados_iniciais():
    return {
        "adms": [
            {"login": "Victor", "senha": "12345", "ativo": True}
        ],
        "dentistas": [
            {"id": "D1", "nome": "Pedro", "cro": "123", "especialidade": "Ortodontia"},
            {"id": "D2", "nome": "Léticia", "cro": "321", "especialidade": "Endodontia"},
            {"id": "D3", "nome": "José", "cro": "999", "especialidade": "Facetas"}
        ],
        "pacientes": [
            {
                "nome": "Enzo",
                "cpf": "15338984200",
                "senha": "123",
                "telefone": "83998279055",
                "observacoes": "",
                "alergias": ""
            },
            {
                "nome": "Paulo",
                "cpf": "12345678910",
                "senha": "321",
                "telefone": "83981212275",
                "observacoes": "",
                "alergias": ""
            }
        ],
        "consultorios": [],
        "agendamentos": []
    }


def salvar_dados(base):
    arquivo = open(CAMINHO_JSON, "w", encoding="utf-8")
    json.dump(base, arquivo, indent=4, ensure_ascii=False)
    arquivo.close()


def carregar_dados():
    arquivo = open(CAMINHO_JSON, "r", encoding="utf-8")
    conteudo = arquivo.read()
    arquivo.close()

    if conteudo.strip() == "":
        base = dados_iniciais()
        salvar_dados(base)
        return base

    return json.loads(conteudo)


def eh_numero(texto):
    if len(texto) == 0:
        return False
    for i in range(len(texto)):
        if texto[i] < "0" or texto[i] > "9":
            return False
    return True


def validar_cpf(cpf):
    if len(cpf) != 11:
        return False
    if eh_numero(cpf) == False:
        return False
    return True


def validar_data(dia):
    if len(dia) != 10:
        return False
    if dia[2] != "/" or dia[5] != "/":
        return False

    for i in range(len(dia)):
        if i != 2 and i != 5:
            if dia[i] < "0" or dia[i] > "9":
                return False

    dia_num = int(dia[0:2])
    mes_num = int(dia[3:5])
    ano_num = int(dia[6:10])

    if ano_num < 2026 or mes_num < 1 or mes_num > 12:
        return False

    dias_no_mes = 31
    if mes_num == 4 or mes_num == 6 or mes_num == 9 or mes_num == 11:
        dias_no_mes = 30
    elif mes_num == 2:
        dias_no_mes = 28
        if ano_num % 400 == 0 or (ano_num % 4 == 0 and ano_num % 100 != 0):
            dias_no_mes = 29

    if dia_num < 1 or dia_num > dias_no_mes:
        return False
    return True


def buscar_paciente_por_cpf(base, cpf):
    for i in range(len(base["pacientes"])):
        if base["pacientes"][i]["cpf"] == cpf:
            return base["pacientes"][i]
    return None


def buscar_dentista_por_id(base, id_dentista):
    for i in range(len(base["dentistas"])):
        if base["dentistas"][i]["id"].lower() == id_dentista.lower():
            return base["dentistas"][i]
    return None


def gerar_comprovante_pdf(paciente, dentista, agendamento):
    data_limpa = agendamento["data"].replace("/", "-")
    hora_limpa = agendamento["horario"].replace(":", "h")
    nome_arquivo = "comprovante_" + paciente["cpf"] + "_" + data_limpa + "_" + hora_limpa + ".pdf"
    caminho_pdf = PASTA_COMPROVANTES + nome_arquivo

    pdf = canvas.Canvas(caminho_pdf)
    pdf.setTitle("Comprovante de Agendamento")

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 800, "CLÍNICA ODONTOLÓGICA VE - COMPROVANTE")
    pdf.line(50, 790, 545, 790)

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 760, "Paciente: " + paciente["nome"])
    pdf.drawString(50, 740, "CPF: " + paciente["cpf"])
    pdf.drawString(50, 720, "Telefone: " + paciente["telefone"])

    pdf.drawString(50, 685, "Dentista: " + dentista["nome"] + " (ID: " + dentista["id"] + ")")
    pdf.drawString(50, 665, "CRO: " + dentista["cro"])
    pdf.drawString(50, 645, "Especialidade: " + dentista["especialidade"])

    pdf.drawString(50, 610, "Data da Consulta: " + agendamento["data"])
    pdf.drawString(50, 590, "Horário: " + agendamento["horario"])

    pdf.line(50, 560, 545, 560)
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawString(50, 540, "Apresente este comprovante na recepção com 10 minutos de antecedência.")

    pdf.save()
    return caminho_pdf


def gerar_relatorio_geral_pdf(base):
    caminho_pdf = PASTA_COMPROVANTES + "relatorio_geral_clinica.pdf"

    pdf = canvas.Canvas(caminho_pdf)
    pdf.setTitle("Relatório Geral da Clínica")

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 800, "RELATÓRIO GERAL - CLÍNICA ODONTOLÓGICA VE")
    pdf.line(50, 790, 545, 790)

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 765, "Total de Dentistas: " + str(len(base["dentistas"])))
    pdf.drawString(50, 745, "Total de Consultórios: " + str(len(base["consultorios"])))
    pdf.drawString(50, 725, "Total de Pacientes: " + str(len(base["pacientes"])))
    pdf.drawString(50, 705, "Total de Consultas Agendadas: " + str(len(base["agendamentos"])))

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(50, 670, "Lista de Agendamentos:")

    y = 645
    pdf.setFont("Helvetica", 10)
    if len(base["agendamentos"]) == 0:
        pdf.drawString(50, y, "Nenhuma consulta agendada no momento.")
    else:
        for i in range(len(base["agendamentos"])):
            consulta = base["agendamentos"][i]
            paciente = buscar_paciente_por_cpf(base, consulta["cpf_paciente"])
            dentista = buscar_dentista_por_id(base, consulta["id_dentista"])

            nome_p = consulta["cpf_paciente"]
            if paciente != None:
                nome_p = paciente["nome"]

            nome_d = consulta["id_dentista"]
            if dentista != None:
                nome_d = dentista["nome"]

            linha = str(i + 1) + ". Data: " + consulta["data"] + " às " + consulta["horario"] + " | Paciente: " + nome_p + " | Dentista: " + nome_d
            pdf.drawString(50, y, linha)
            y = y - 18
            if y < 60:
                pdf.showPage()
                pdf.setFont("Helvetica", 10)
                y = 800

    pdf.save()
    return caminho_pdf