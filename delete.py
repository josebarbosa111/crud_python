import mysql.connector

# conexão com o banco de dados db_nota
conexao = mysql.connector.connect(host='localhost',database='db_nota',user='root',password='root')

#Criar a instrução que será executado no banco

nr_cnpj = input('Digite o CNPJ que deseja deletar: ')

update_cliente = f"delete from tb_cliente where nr_cnpj = '{nr_cnpj};"

# Comandos para executar dentro do banco de dados no banco db_nota

cursor = conexao.cursor()
cursor.execute(update_cliente)
conexao.commit()
print("deletedo com Sucesso!")