import pandas as pd
df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10)) #quando eu quiser ver se estar rodando a quantidade de linhas

#pip install openpyxl (instalar para usar arquivo excel)

print('\nMaior Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].max()) # maior Faturamento total 

print('\nMenor Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].min()) # menor Faturamento total 

print('\nMédia Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].mean()) # maior Faturamento total 

print('\nTotal Geral de Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].sum()) # maior Faturamento total 