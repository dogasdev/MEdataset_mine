import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

df = pd.read_csv("dados/piracydataset.csv")

print("Colunas disponíveis:")
print(df.columns)

split_version = df['version'].str.split(',')

edicao = []
tipo_conta = []

for item in split_version:
    if len(item) == 2:
        edicao.append(item[0].strip())
        tipo_conta.append(item[1].strip())
    elif len(item) == 1:
        edicao.append(item[0].strip())
        tipo_conta.append(None)
    else:
        edicao.append(None)
        tipo_conta(None)

df['edition'] = edicao
df['account_type'] = tipo_conta

colunas = ['edition', 'client', 'account_type']
df_sel = df[colunas]

print("\nColunas selecionadas:")
print(df_sel.head())

contagem = df_sel['account_type'].value_counts(dropna=False)
print("\nContagem por tipo de conta:")
print(contagem)

contagem.plot(kind='bar', color=['orange', 'green'])
plt.title('Pirata vs Original')
plt.xlabel('Tipo de Conta:')
plt.ylabel('Quantidade:')
plt.xticks(rotation=0)
plt.show()

versao_cliente = df_sel.groupby(['edition', 'client']).size().unstack().fillna(0)

print("\nDistribuição de clientes por edição e cliente:")
print(versao_cliente)

versao_cliente.plot(kind='bar', stacked=True)
plt.title('Clientes por Edição')
plt.xlabel('Edição')
plt.ylabel('Quantidade de Clientes')
plt.xticks(rotation=45)
plt.legend(title='Cliente')
plt.tight_layout()
plt.show()
