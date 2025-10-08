import mysql.connector

# conexão com o banco de dados db_nota
conexao = mysql.connector.connect(host='localhost',database='db_nota',user='root',password='root')

#Criar a instrução que será executado no banco

nr_cnpj = input('Digite o CNPJ: ')
nm_razao_social = input('Digite o nome novo: ')

update_cliente = f"update tb_cliente set nm_razao_social = '{nm_razao_social}' where nr_cnpj = '{nr_cnpj}';"

# Comandos para executar dentro do banco de dados no banco db_nota

cursor = conexao.cursor()
cursor.execute(update_cliente)
conexao.commit()
print("Atualizado com Sucesso!")