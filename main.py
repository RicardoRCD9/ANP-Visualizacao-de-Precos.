import pandas as pd
import time

anp = pd.read_csv('Preços semestrais - AUTOMOTIVOS_2026.01.csv', sep=';')

print(anp.head())

def menu():
    linha = '=-=' * 14
    print(linha)
    print('|| Menu ||'.center(len(linha)))
    print(linha)
    print('''
    [ 1 ] \u2192 Verificar preços (tabela completa)
    [ 2 ] \u2192 Filtrar por estado (UF)
    [ 3 ] \u2192 SAIR...
    ''')
    opcao = input('Digite uma opção: ')
    return opcao

escolha = menu()

if escolha == '1':
    print(anp)
elif escolha == '2':
    uf = input('Escolha o Estado (ex: SC, PR, RS...): ').strip().upper()
    dataframe = pd.read_csv('Preços semestrais - AUTOMOTIVOS_2026.01.csv', sep=';')
    
    filtro = dataframe[dataframe['Estado - Sigla'] == uf]
    print(filtro)


