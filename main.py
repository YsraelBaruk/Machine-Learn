import pandas as pd
from sklearn.linear_model import LinearRegression

arquivo = "crocodile_dataset.csv"
dados = pd.read_csv(arquivo)

print("Colunas disponíveis no arquivo:")

dadosRename = dados.rename(columns={
  'Observation ID': 'id',
  'Common Name': 'name',
  'Scientific Name': 'scientific',
  'Family': 'family',
  'Genus': 'genus',
  'Observed Length (m)': 'length',
  'Observed Weight (kg)': 'weight',
  'Age Class': 'age',
  'Sex': 'sex',
  'Date of Observation': 'date',
  'Country/Region': 'country',
  'Habitat Type': 'habitat',
  'Conservation Status': 'status',
})

print(dadosRename.columns)

col_x = input("Digite o nome da coluna X: ")
col_y = input("Digite o nome da coluna Y: ")

X = dadosRename[[col_x]].values
Y = dadosRename[col_y].values

modelo = LinearRegression()
modelo.fit(X, Y)

valor_x = float(input(f"Digite um valor para {col_x}: "))
valor_y_pred = modelo.predict([[valor_x]])

print(f"Para {col_x} = {valor_x}, o valor previsto de {col_y} é {valor_y_pred[0]:.2f}")