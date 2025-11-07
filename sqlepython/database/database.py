import sqlite3



class Database:
    def __init__(self):
        self.arquivo = "veiculos.db" #aquivo do meu db

    def enable_debug(self):
        self.debug = True
    def disable_debug(self):
        self.debug = False
        
        
    def connect(self):
        self.comn = sqlite3.connect(self.arquivo) # instancia da minha conexao
        self.cursor = self.comn.cursor() # inicio da conexao

    def criar_tabela_veiculos(self):
        sql = '''CREATE TABLE veiculos (
        id INTEGER PRIMARY KEY,
        marca TEXT NOT NULL,
        modelo TEXT NOT NULL,
        ano TEXT NOT NULL,
        cor TEXT NOT NULL,
        placa TEXT NOT NULL,
        UNIQUE (placa))'''
       
        try:
           self.cursor.execute(sql)
           
        except Exception as e:
           print(f"Erro ao criar a tabela! Erro {e}")
           if self.debug:
               raise
    
    
    def inserir_veiculo(self,
                           modelo: str, 
                           marca: str, 
                           cor: str,
                           ano: int,
                           placa: str):
        try: 
            self.cursor.execute(f'''INSERT INTO veiculos 
                            (modelo, marca, ano, cor, placa)
                             VALUES (?, ?, ?, ?, ?)''',
                            (modelo, marca, ano, cor, placa))
            self.comn.commit()
        except Exception as e:
            print(f"Erro ao inserir dados na tabela Veiculos! Erro {e}")
            if self.debug:
                raise

    def buscar_veiculo(self):
            try:
                self.cursor.execute('''SELECT * FROM veiculos''')
                resultados = self.cursor.fetchall()
                self.comn.commit()
                return resultados
            except Exception as e:
                print(f"Erro ao buscar veículos! Erro: {e}")
                if self.debug:
                    raise 

    def apagar_veiculo(self, placa):
        try:
            self.cursor.execute(f'''DELETE FROM veiculos
                    WHERE placa = ?''',
                    (placa,))
            self.comn.commit()
        except Exception as e:
            print(f"Erro ao apagar veículo! Erro: {e}")
            if self.debug:
                raise

if __name__ == "__main__":
    db = Database()
    db.connect()
    # db.criar_tabela_veiculos()
    # db.inserir_veiculo(modelo = "Voyage",
    #                          marca = "Volkswagen",
    #                          ano = 2015,
    #                          cor = "Preto",
    #                          placa = "ABC-1234")
    # print("Veiculos na base de dados:")
    for veiculo in db.buscar_veiculo():
        print(list(veiculo))
    
    # db.apagar_veiculo("ABC-1234")
    
    # print("Veiculos na base de dados após apagar:")
    # for veiculo in db.buscar_veiculo():
    #     print(list(veiculo))
    
