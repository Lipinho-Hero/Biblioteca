from uteis import funcoesbiblioteca


RESET = "\033[0m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
VERMELHO = "\033[31m"
class biblioteca():
    def __init__(self, MAX_LIVROS,Cadastrados, MAX_EMPRESTIMOS,Cad_leitor):
        self.Leitores = []
        self.Livros = []
        self.Cadastrados = Cadastrados
        self.Cad_leitor = Cad_leitor
        self.Emprestimos = []
        self.MAX_LIVROS = MAX_LIVROS
        self.MAX_EMPRESTIMOS = MAX_EMPRESTIMOS  #máximo de emprestimos por pessoa
    
    def cadastrar_livro(self):
        if len(self.Livros) >= self.MAX_LIVROS:
            print("Não cabem mais livros.")
        else:
            nome = str(input("Digite o nome do livro: "))
            autor = str(input("Digite o autor do livro: "))
            autor = autor.capitalize()
            ano = input("Digite o ano de Lançamento: ")
            self.Cadastrados += 1
            self.Livros.append(Livro(nome, autor,self.Cadastrados, ano))
            print(VERDE+"Livro cadastrado com sucesso!\n"+RESET)
    
    def cadastrar_leitor(self):
        funcoesbiblioteca.titulo("Cadastro de leitor")
        while True:
            try:
                nom = str(input('Digite o seu nome: '))
                nom = nom.capitalize()
                ida = int(input('Digite a sua idade: '))
                mail = input("Digite o seu E-Mail: ")
                if mail.count('@') != 1:
                    NameError
            except:
                print(VERMELHO+"valores incorretos"+RESET)
            else:
                break
        sen = input("Crie uma senha: ") 
        self.Cad_leitor += 1
        self.Leitores.append(leitor(nome=nom, idade=ida, Email=mail, senha=sen, num=self.Cad_leitor))   
    
    def entrar_conta(self):
        funcoesbiblioteca.titulo("Entrar na conta")
        confirm = 0
        E = input("Digite o E-mail da conta: ")
        for leitor in self.Leitores:
            if leitor.Email == E:
                confirm = 1
                sencorrect = leitor.senha
                usuario = leitor.Nome
        if confirm == 0:
            print("E-mail não encontrado")
        else: 
            senconfirm = input('Digite a senha: ')
            if senconfirm == sencorrect:
                print(VERDE+'Senha correta!'+RESET)
                print("Bem Vindo!!")
                return usuario
            else:
                print(VERMELHO+'SENHA INCORRETA!!'+RESET)
        
    
    def emprestar_livro():
        pass
    
    def lista_livros(self):
        if not self.Livros:
            print(AMARELO+"Nenhum livro cadastrado."+RESET)
        else:
            funcoesbiblioteca.titulo(f"Livros cadastrados: {self.Cadastrados}")
            for Livro in self.Livros:
                print(f'Livro {Livro.Numero}:')
                print(f'Nome: {Livro.Nome}')
                print(f'Autor: {Livro.Autor}')
                print(f'Ano: {Livro.Ano}\n')
                
    
    def lista_emprestimos():
        pass
    
    def lista_leitores(self):
        if not self.Leitores:
            print(AMARELO+"Nenhum usuário cadastrado."+RESET)
        else:
            funcoesbiblioteca.titulo(f'Usuários cadastrados: {self.Cad_leitor}')
            for leitor in self.Leitores:
                print(f"Nome: {leitor.Nome}")
                print(f'')
                
    
    def remover_livro(self):
        biblioteca.lista_livros(self)
        if self.Cadastrados > 0:
            print("Escolha um livro para remover da Biblioteca")
            remover = int(input('Numero para remoção: '))
            self.Livros.pop(remover-1)
            self.Cadastrados -= 1
            N=1
            for Livro in self.Livros:
                Livro.Numero = N
                N +=1
            print(VERDE+"Livro removido com sucesso!\n"+RESET)
            
    
    

class Livro():
    def __init__(self, Nome, Autor,Numero,Ano):
        self.Nome = Nome
        self.Autor = Autor
        self.Numero = Numero
        self.Ano = Ano
        #self.Disponivel = Disponivel   
        
    def imprimir(self):
        atributos = self.__dict__.items()
        print(tabulate(atributos, headers=["Atributo", "Valor"], tablefmt="fancy_grid"))
        
    def __str__(self):
        atributos = self.__dict__.items()
        return Livro


class pessoa():
    def __init__(self, Nome, Idade):
        self.Nome = Nome
        self.Idade = Idade
        #self.Sexo = Sexo
        
    def imprimir(self):
        atributos = self.__dict__.items()
        print(tabulate(atributos, headers=["Atributo", "Valor"], tablefmt="fancy_grid"))



class leitor(pessoa):
    def __init__(self, nome, idade, Email,senha,num):
        super().__init__(nome, idade)
        self.livros = []
        self.Email = Email
        self.senha = senha
        self.num = num

    def devolver():
        pass


