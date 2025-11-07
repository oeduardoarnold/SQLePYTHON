import re
from datetime import date
from app.utils.exceptions import AnoInvalidoError, DadosInvalidosError, PlacaInvalidaError

class Veiculo:
    """
    Classe base para implementação de um sistema de frota
    """
    def __init__(self, marca: str, 
                       modelo: str, 
                       cor: str, ):
        self.marca = marca
        self.modelo = modelo
        self.ano = 0
        self.cor = cor
        self.placa = ""
    
    
    def set_ano(self, ano):
        try:
            ano = int(ano)
            if ano < 1900:
                raise AnoInvalidoError("Ano inválido! Deve ser um número inteiro maior que 1900.")
            
            hoje = date.today()
            if ano > hoje.year + 1:
                raise AnoInvalidoError("Ano inválido! Não pode ser maior que o ano atual.")
            self.ano = ano
            return True
        except Exception as erro:
            print(f"Erro: {erro}")
            return False
    
    def set_placa(self, placa):
        try:
            import re
            placa_limpa = placa.replace("-", "").upper()
            placa_limpa = placa_limpa.replace(" ", "")
            limite = "M"
            padrao_antigo = r'^[A-Z]{3}-\d{4}$'
            padrao_mercosul = r'^[A-Z]{3}\d[A-' + limite +r']\d{2}$'
            print(padrao_mercosul)
            if re.match(padrao_antigo, placa_limpa):
                pass
            elif re.match(padrao_mercosul, placa_limpa):
                pass
            else:
                raise
            self.placa = placa_limpa
            return True
        except Exception as erro:
            print(f"Erro: {erro}")
            return False
    

    def exibir_informacoes(self):
        infos  = f"Modelo: {self.modelo},\n" 
        infos += f"marca: {self.marca},\n" 
        infos += f"ano: {self.ano},\n" 
        infos += f"cor: {self.cor},\n" 
        infos += f"placa: {self.placa}\n"
        return infos