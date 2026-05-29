# pip install sqlalchemy pymysql
from sqlalchemy import create_engine
import pandas as pd 

host = 'localhost'
user = 'root'
password = ''
database = 'bd_pedidos'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# conectando no banco
try:
    df_clientes = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)

    print(df_clientes.head())  # teste a conexão
    print(df_itens.head()) 
    print(df_pedidos.head()) 
    print(df_produtos.head()) 
except Exception as e:
    print(f'Falha na conexão {e}')

# Juntando os dataframes
try:
    df_merge1 = pd.merge(df_pedidos, df_clientes, on='codigo_cliente')
    print(df_merge1)