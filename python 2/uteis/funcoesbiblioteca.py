import os
import platform


RESET = "\033[0m"
VERDE = "\033[32m"
def titulo(msg, n = 0):
    if n == 0:
        n = int(len(msg)*2)
    a = int(n/4)
    print('-'*n)
    print(' '*a, end='') 
    print(msg)
    print('-'*n)

def menu_opcoes(opcoes,tit=0):
    if tit != 0:
        titulo(tit)
    for i in range(0, len(opcoes)):
        print(f'{i} - {opcoes[i]}')
        
def limpar_terminal():
    input("Aperte Enter para continuar")
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')
        

        




