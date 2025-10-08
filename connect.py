# importar o modulo de mysql
import mysql.connector

conexao = mysql.connector.connect(host='localhost',database='db_nota',user='root',password='root')

# if conexao.is_connected():
#     db_info = conexao.get_server_info()
#     print('Conectado no servidor mysql', db_info )
#     #criando cursor para manipular o banco de dados
#     cursor = conexao.cursor()
#     cursor.execute('select database();')
#     linha = cursor.fetchone()
#     print('Conectado ao banco de dados', linha)
criar_tabela = """create table tb_cliente(
                    nr_cnpj char(14) primary key,
                    nm_razao_social varchar(30) not null,
                    nm_pais varchar(20),
                    nm_email varchar(40) not null
                    );

                    create table tb_produto(
	                  cd_produto int auto_increment primary key,
                    nm_produto varchar(25) not null,
                    vl_unitario decimal(5,2) not null
                    );

                    create table tb_nota(
                    cd_nota int auto_increment primary key,
                    dt_emissao date not null,
                    dt_envio date not null,
                    vl_total decimal(6,2),
                    fk_nr_cnpj char(14),
                    foreign key (fk_nr_cnpj) references tb_cliente (nr_cnpj)
                );
                    create table tb_produto_nota(
                    cd_item int auto_increment primary key,
                    fk_cd_produto int,
                    foreign key (fk_cd_produto) references tb_produto (cd_produto),
                    fk_cd_nota int,
                    foreign key (fk_cd_nota) references tb_nota (cd_nota),
                    qt_produto int not null,
                    vl_total_item decimal(5,2)
                    );

                  """

cursor = conexao.cursor()
cursor.execute(criar_tabela)
print("Tabela criada com sucesso")

                