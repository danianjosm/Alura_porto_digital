import os  
restaurantes = [{"nome":"praça", "categoria":"Japonesa", "Ativo":False},
                {"nome":"Pizza suprema", "categoria":"Italiana", "Ativo":True},
                {"nome":"sabor de casa", "categoria":"Brasileira", "Ativo":False}] # lista de dicionarios. chave e valor 

def exibir_nome_do_programa():
    print("SABOR DE CASA")

def exibir_opcoes():    
    print("1. Cadastrar restaurante") # aula 1
    print("2. Listar restaurantes") # aula 1
    print("3. Alternar estado do restaurantes") # aula 1
    print("4. Sair") # aula 1

def finalizar_app():
    exibir_subtitulo("Encerrando o app\n")

def voltar_ao_menu_princiapal():
    input("digite uma tecla para voltar ao menu principal ")

def opcao_invalida():
    print("opção invalida!\n")
    voltar_ao_menu_princiapal()

def exibir_subtitulo(texto):
    os.system("cls")
    linha = "*" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastar_novo_restaurante():
    """Essa função é responsavel por cadastrar um novo restaurante
    
    Inputs: 
    - Nome do restaurante 
    - Categoria 

    Outputs:
    - Adiciona um novo restaurante a lista de restaurantes 
    
    """
    exibir_subtitulo("Cadastro de novos restaurantes")
    nome_do_restaurante  = input("Digite o nome do restaurante, para realizar o cadastro: ")  
    categoria = input(f"Digite o nome da categor do restaurante {nome_do_restaurante}: ")
    dados_do_restaurante = {"nome": nome_do_restaurante, "categoria": categoria, "Ativo": False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso! ")
    voltar_ao_menu_princiapal()

def listar_restaurantes():
    exibir_subtitulo("Listando os restaurantes\n")

    print(f"{"nome do restaurante".ljust(22)}  |  {"categoria".ljust(20)}  |{"status"}")
    for restaurante in restaurantes: # para cada = for na lista = in 
        nome_restaurante = restaurante ["nome"]
        categoria = restaurante["categoria"]
        ativo = "ativado " if restaurante['Ativo'] else "desativado"
        print(f"- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")

    voltar_ao_menu_princiapal()

def alternar_estado_restaurante():
    exibir_subtitulo("alternando estado do restaurante ")
    nome_restaurante = input("Digite o nome do restaurante que deseja alternar o estado")
    restaurante_encontrado = False

    for restaurante in restaurantes:   # para cada restaurante 
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado  = True
            restaurante["Ativo"] = not restaurante["Ativo"]
            mensagem = f"O restaurante {nome_restaurante} foi ativado com  sucesso " if restaurante["Ativo"] else f"O restaurante{nome_restaurante} foi desativado com sucesso"
            print(mensagem)
    if not restaurante_encontrado:
        print("O restaurante não foi encontrado")
    voltar_ao_menu_princiapal

    

def escolher_opcao():

    try:
        opcao_do_usuario: int  = int(input("Escolha um numero: ")) # usuario escolhe a opção

        if opcao_do_usuario == 1:   
            cadastar_novo_restaurante()
        elif opcao_do_usuario == 2:
             listar_restaurantes()    
        elif opcao_do_usuario ==3:
            alternar_estado_restaurante()
        elif opcao_do_usuario == 4: 
            finalizar_app()
        else:
            opcao_invalida()
    except ValueError:
        opcao_invalida()
def main():
    while True:
        os.system("cls")
        exibir_nome_do_programa()
        exibir_opcoes()
        escolher_opcao()

if __name__ == "__main__": # pra falar pro python "esse é o arquivo principal" main = principal
  main()