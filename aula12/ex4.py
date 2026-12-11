import pandas as pd

dados = {
    'nome': ['Alice', 'Bob', 'Charlie', 'David'],
    'idade': [25, 30, 35, 40],
    'media': [8.5, 7.2, 9.1, 6.8],
}

df = pd.DataFrame(dados)
print(df)