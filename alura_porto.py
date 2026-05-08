import os  
restaurantes = [{"nome":"praça", "categoria":"Japonesa", "Ativo":False},
                {"nome":"Pizza suprema", "categoria":"Italiana", "Ativo":True},
                {"nome":"sabor de casa", "categoria":"Brasileira", "Ativo":False}] # lista de dicionarios. chave e valor 

def exibir_nome_do_programa():
    print("SABOR DE CASA")

def exibir_opcoes():    
    print("1. Cadastrar restaurante") # aula 1
    print("2. Listar restaurantes") # aula 1
    print("3. Ativar restaurantes") # aula 1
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
    print(texto)


def cadastar_novo_restaurante():
    exibir_subtitulo("Cadastro de novos restaurantes")
    nome_do_restaurante  = input("Digite o nome do restaurante, para realizar o cadastro: ")  
    categoria = input(f"Digite o nome da categor do restaurante {nome_do_restaurante}: ")
    dados_do_restaurante = {"nome": nome_do_restaurante, "categoria": categoria, "Ativo": False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso! ")
    voltar_ao_menu_princiapal()

def listar_restaurantes():
    exibir_subtitulo("Listando os restaurantes\n")

    for restaurante in restaurantes: # para cada = for na lista = in 
        nome_restaurante = restaurante ["nome"]
        categoria = restaurante["categoria"]
        ativo = restaurante['Ativo']
        print(f"- {nome_restaurante} | {categoria} | {ativo}")

    voltar_ao_menu_princiapal()
    

def escolher_opcao():

    try:
        opcao_do_usuario: int  = int(input("Escolha um numero: ")) # usuario escolhe a opção

        if opcao_do_usuario == 1:   
            cadastar_novo_restaurante()
        elif opcao_do_usuario == 2:
             listar_restaurantes()    
        elif opcao_do_usuario ==3:
            print("Ativar restaurante")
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