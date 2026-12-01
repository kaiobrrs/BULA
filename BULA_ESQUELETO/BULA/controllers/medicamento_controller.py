from models.medicamento_model import criar_medicamento
from utils.arquivos import ler_registros, salvar_registros

ARQUIVO = "medicamentos.txt"
CAMPOS = ("id", "usuario_id", "nome", "dose")

#CADASTRAR OS MEDICAMENTOS:
def carregar():
    return ler_registros(ARQUIVO, CAMPOS)   #IMPORTADA RECENTEMENTE

#ASSOCIAR OS MEDICAMENTOS AO USUÁRIO:
def meus_medicamentos(usuario):
    meus = []
    for item in carregar():      
        if item["usuario_id"] == usuario["id"]:
            meus.append(item)
    return meus   #RETOMAMOS AOS MEDICAMENTOS CADASTRADOS PELO USUÁRIO

#MOSTRAR OS MEDICAMENTOS
def listar_medicamentos(usuario):
    medicamentos = meus_medicamentos(usuario)
    print("\n--- MEDICAMENTOS ---")
    if not medicamentos:
        print("Nenhum medicamento cadastrado.")
    for item in medicamentos:
        print(item["id"], "-", item["nome"], "| Dose:", item["dose"])

#CADASTRAR MEDICAMENTOS:
def cadastrar_medicamento(usuario):
    nome = input("Medicamento: ").strip()
    dose = input("Dose: ").strip()
    if not nome or not dose:
        print("Preencha nome e dose.")
        return      #ENCERRA A FUNÇÃO IMEDIATAMENTE

    medicamentos = carregar()
    novo_id = str(len(medicamentos) + 1)  #CONTABILIZAR A QUANTIDADE DE MEDICAMENTOS +1 (CONTABILIZAR O PROXIMO ID JÁ PENSANDO NA QUANTIDADE ATUAL)
    medicamentos.append(criar_medicamento(novo_id, usuario["id"], nome, dose))   #FUNÇÃO QUE DEVOLVE UM DICIONARIO {}
    salvar_registros(ARQUIVO, medicamentos, CAMPOS)
    print("Medicamento cadastrado!")

#EDITAR MEDICAMENTO
def editar_medicamento(usuario):
    listar_medicamentos(usuario)    #MOSTRA OS MEDICAMENTOS CADASTRADOS POR ESSE USUÁRIO
    escolha = input("ID para editar: ")

    for item in carregar():
        if item["id"] == escolha and item["usuario_id"] == usuario["id"]:
            nome = input("Novo nome (Enter mantém): ").strip()
            dose = input("Nova dose (Enter mantém): ").strip()
            if nome:                       #CASO O NOME TENHA SIDO MUDADO
                item["nome"] = nome         #SUBSTITUÍ O NOME CADASTRADA PELO NOVO NOME
            if dose:                       #CASO A DOSE TENHA SIDO MUDADA
                item["dose"] = dose         #SUBSTITUÍ A DOSE CADASTRADA PELA NOVA DOSE
            todos = carregar() 
            for registro in todos:
                if registro["id"] == escolha and registro["usuario_id"] == usuario["id"]:
                    registro.update(item)
            salvar_registros(ARQUIVO, todos, CAMPOS)
            print("Medicamento atualizado!")
            return
    print("Medicamento não encontrado.")

#EXCLUIR MEDICAMENTO
def excluir_medicamento(usuario):
    listar_medicamentos(usuario)
    escolha = input("ID para excluir: ")
    todos = carregar()
    novos = [m for m in todos if not (   #LIST COMPREHENSION
        m["id"] == escolha and m["usuario_id"] == usuario["id"]   #SE O MEDICAMENTO FOR O ESCOLHIDO E PERTENCER AO USUÁRIO, ELE NÃO ENTRA NA LISTA
    )]

    if len(novos) == len(todos):
        print("Medicamento não encontrado.")
        return

    salvar_registros(ARQUIVO, novos, CAMPOS)
    from controllers.horario_controller import excluir_horarios_do_medicamento
    excluir_horarios_do_medicamento(usuario, escolha)
    print("Medicamento excluído!")

#TELA DE ABERTURA DO BULA
def menu_medicamentos(usuario):
    while True:         #LAÇO DE REPETIÇÃO PARA QUE SÓ ENCERRE O MENU QUANDO FOR SOLICITADO
        print("\n1 - Cadastrar | 2 - Listar | 3 - Editar | 4 - Excluir | 0 - Voltar")
        opcao = input("Escolha: ")
        if opcao == "1":
            cadastrar_medicamento(usuario)
        elif opcao == "2":
            listar_medicamentos(usuario)
        elif opcao == "3":
            editar_medicamento(usuario)
        elif opcao == "4":
            excluir_medicamento(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
