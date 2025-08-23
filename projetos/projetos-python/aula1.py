#logica de programcao
#passo 1-percorrer todos os arquivos da pasta base de dados (Pasta Vendas)



#passo 2-importar as bases de dados de vendas
import os
import pandas as pd



lista_arquivos = os.listdir ("C://Users/user/workspace/01-15 - Curso de Python - Aula 1-20250727T222304Z-1-001/01-15 - Curso de Python - Aula 1/Vendas")
#print (lista_arquivos)


#passo 3-tratar / compilar as bases de dados
tabela_total = pd.DataFrame()
for arquivo in lista_arquivos:
    #print(arquivo)
    #avaliar se arquivos sao do tipo de Vendas
    #importar arquivo
    if "vendas" in arquivo.lower():
        tabela = pd.read_csv (f"C://Users/user/workspace/01-15 - Curso de Python - Aula 1-20250727T222304Z-1-001/01-15 - Curso de Python - Aula 1/Vendas/{arquivo}")
        tabela_total.concat(tabela)



#passo 4-calulcar os produtos mais vendidos (quantidade)

#passo 5-calcular o produtos que mais faturou (faturamento)
#passo 6-calcular a loja/cidade que mais vendeu (faturamento) - criar um dashboard


