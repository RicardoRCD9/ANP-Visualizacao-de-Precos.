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
    [ 1 ] \u2192 Verificar tabela completa (download CSV).
    [ 2 ] \u2192 Filtrar por estado (UF)
    [ 3 ] \u2192 Filtrar por município
    [ 4 ] \u2192 SAIR...
    ''')
    opcao = input('Digite uma opção: ')
    return opcao

while True:
    escolha = menu()

    if escolha == '1':
        print('Gerando arquivo, aguarde...')
        anp.to_csv('tabela_completa_anp.csv', sep=';', index=False, encoding='utf-8-sig')
        print('Arquivo salvo com sucesso.')
    elif escolha == '2':
        uf = input('Digite a sigla do estado (ex: SC, PR, RS): ').strip().upper()
        filtro = anp[anp['Estado - Sigla'] == uf]
        while True:    
            download = input('Gostaria de fazer o download do CSV? (Sim/Não): ').strip().upper()
            if download == 'SIM':
                filtro.to_csv(f'Filtro{uf}.csv', sep=';', index=False, encoding='utf-8-sig')
                break
            elif download in ('NÃO', 'NAO'):
                print(filtro)
                break
            else:
                print('Valor inválido, digite "SIM" ou "NÃO"!')
    elif escolha == '3':
        municipio = input('Digite o nome do municipio: ').strip().upper()
        filtro = anp[anp['Municipio'] == municipio]
        filtro.to_csv(f'Municipio.csv',sep=';', index=False, encoding='utf-8-sig')
        print(filtro)
    elif escolha == '4':
        print('\nPrograma encerrado.')
        break
    else:
        print('Escolha uma opção válida!')
        time.sleep(1.5)
        print('\nVoltando ao menu em...')
        for c in range(3, 0, -1):
            print(f'{c}...')
            time.sleep(0.5)
