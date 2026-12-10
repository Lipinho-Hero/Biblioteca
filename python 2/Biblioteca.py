from uteis import funcoesbiblioteca
from uteis import OBJETOSbiblioteca


VERMELHO = "\033[31m"
RESET = "\033[0m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
ROXO = "\033[34m"
opcoes = ['Sair','Cadastrar Livro', 'Entrar','Listar Livros','Remover Livro']
biblioteca1 = OBJETOSbiblioteca.biblioteca(MAX_LIVROS=10,Cadastrados=0,MAX_EMPRESTIMOS=3,Cad_leitor=0)
Usuário = ''
c = 0
while True:
    funcoesbiblioteca.titulo('Biblioteca Virtual')
    if Usuário != '':
        print(f'Bem Vindo(a) {Usuário}')
        if c == 0:
            opcoes.append('Emprestimo')
            c =1
        else:
            if opcoes.count('Emprestimo') > 0:
                opcoes.pop(5)
    funcoesbiblioteca.menu_opcoes(opcoes)
    opcao = input('Escolha a opção desejada: ')
    
    if opcao == '0':  #Sair do programa
        print(VERDE+"Saindo do programa, volte sempre"+RESET)
        break 
    
    elif opcao == '1':  #Cadastrar livro
        biblioteca1.cadastrar_livro()
        funcoesbiblioteca.limpar_terminal()

    elif opcao == '2':   #Cadastrar leitor / entrar na conta  #X
        print("1 - Cadastrar novo leitor")
        print("2 - Login")
        op = input('Opção: ')
        if op == '1':
            biblioteca1.cadastrar_leitor()
        elif op == '2':
            Usuário = biblioteca1.entrar_conta()
        funcoesbiblioteca.limpar_terminal()

    elif opcao == '3':   #Listar livros
        biblioteca1.lista_livros()
        funcoesbiblioteca.limpar_terminal()
        
    elif opcao =='4':  #Remover livro  
        biblioteca1.remover_livro()
        funcoesbiblioteca.limpar_terminal()

    elif opcao == '5':   #Emprestimos  #X
        biblioteca1.emprestar_livro()
        funcoesbiblioteca.limpar_terminal()

    elif opcao == '6':   #Listar Emprestimo   #X
        biblioteca1.lista_emprestimos()
        funcoesbiblioteca.limpar_terminal()
        
    elif opcao == '99':  #Listar leitores  
        biblioteca1.lista_leitores()
        funcoesbiblioteca.limpar_terminal()

    else:
        print(VERMELHO+'Opção inválida'+RESET)
        funcoesbiblioteca.limpar_terminal()
        

        