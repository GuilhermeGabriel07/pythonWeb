import pandas as pd
import os

ARQUIVO = "pedidos.xlsx"

# Cria arquivo se não existir
if not os.path.exists(ARQUIVO):
    df = pd.DataFrame(columns=["ID", "Cliente", "Produto", "Quantidade", "Valor"])
    df.to_excel(ARQUIVO, index=False)
    print("Planilha criada com sucesso!")
else:
    df = pd.read_excel(ARQUIVO)

#funções CRUD
def listar_pedidos():
    print("\nLISTA DE PEDIDOS:")
    print(df if not df.empty else "Nenhum pedido encontrado.")

def adicionar_pedido():
    global df
    print("\n➕ ADICIONAR PEDIDO")
    novo_id = int(input("ID: "))
    cliente = input("Cliente: ")
    produto = input("Produto: ")
    quantidade = int(input("Quantidade: "))
    valor = float(input("Valor: "))

    novo = pd.DataFrame({
        "ID": [novo_id],
        "Cliente": [cliente],
        "Produto": [produto],
        "Quantidade": [quantidade],
        "Valor": [valor]
    })
    df = pd.concat([df, novo], ignore_index=True)
    salvar()

def atualizar_pedido():
    global df
    print("\nATUALIZAR PEDIDO")
    id_alvo = int(input("Digite o ID do pedido a atualizar: "))

    if id_alvo in df["ID"].values:
        campo = input("Campo para alterar (Cliente, Produto, Quantidade, Valor): ")
        if campo in df.columns:
            novo_valor = input(f"Novo valor para {campo}: ")
            # Converter tipo conforme o campo
            if campo == "Quantidade":
                novo_valor = int(novo_valor)
            elif campo == "Valor":
                novo_valor = float(novo_valor)

            df.loc[df["ID"] == id_alvo, campo] = novo_valor
            salvar()
            print("Pedido atualizado com sucesso!")
        else:
            print("Campo inválido.")
    else:
        print("ID não encontrado.")

def deletar_pedido():
    global df
    print("\n DELETAR PEDIDO")
    id_del = int(input("Digite o ID do pedido a deletar: "))

    if id_del in df["ID"].values:
        df = df[df["ID"] != id_del]
        salvar()
        print("Pedido deletado com sucesso!")
    else:
        print("ID não encontrado.")

def salvar():
    df.to_excel(ARQUIVO, index=False)
    print("💾 Alterações salvas no Excel!")


while True:
    print("""
=========== MENU ===========
1 - Listar pedidos
2 - Adicionar pedido
3 - Atualizar pedido
4 - Deletar pedido
0 - Sair
============================
""")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        listar_pedidos()
    elif opcao == "2":
        adicionar_pedido()
    elif opcao == "3":
        atualizar_pedido()
    elif opcao == "4":
        deletar_pedido()
    elif opcao == "0":
        print("👋 Saindo do sistema...")
        break
    else:
        print("Opção inválida, tente novamente.")
    input("\nPressione Enter para continuar...")