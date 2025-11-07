# importa as classes pais
from .carro_combustao import CarroCombustao
from .carro_eletrico import CarroEletrico

# criação e passagem das classes pais para a classe filho
class CarroHibrido(CarroCombustao, CarroEletrico):
    """
    Classe que implementa métodos espefícicos para veículos que 
    possuem combustão interna e motor elétrico.
    Args:
        CarroCombustao (classe): classe pai CarroCombustao
        CarroEletrico (classe): classe pai CarroEletrico
    """
    # construtor da classe
    def __init__(self, marca: str, modelo: str, cor: str,
                 volume_motor: float, n_portas: int, n_cilindros: int, 
                 volume_tanque: float, volume_total_tanque: float,
                 potencia_motor: float, n_motores: int, 
                 capacidade_bateria: float, carga_bateria: float,
                 tipo: str):
        """
        Construtor da Classe Carro Hibrido
        Args:
            marca (str): _description_
            modelo (str): _description_
            ano (int): _description_
            cor (str): _description_
            placa (str): _description_
            volume_motor (float): _description_
            n_portas (int): _description_
            n_cilindros (int): _description_
            volume_tanque (float): _description_
            potencia_motor (float): _description_
            n_motores (int): _description_
            capacidade_bateria (float): _description_
            carga_bateria (float): _description_
        """
        # usamos a classe combustao para os atributos e metodos 
        # que também são utilizados pela classe pai
        CarroCombustao.__init__(self, marca, modelo, cor, 
                    volume_motor, n_portas, n_cilindros, volume_tanque, volume_total_tanque) # combustao
        # usamos a classe eletrico para os atributos e metodos 
        # que também são utilizados pela classe pai
        CarroEletrico.__init__(self, marca, modelo, cor,
                    potencia_motor, n_portas, n_motores, capacidade_bateria, carga_bateria) # eletrico
        self.tipo = tipo # atributo especifico para o carro hibrido
        
    def exibir_informacoes(self):
        infos = CarroCombustao.exibir_informacoes(self)
        # retorna a strig complete, mas com infos repetidas
        infos_eletrico = CarroEletrico.exibir_informacoes(self)
        # para separar, usamos a palavra que separa o que repete 'Potencia'
        infos_eletrico = infos_eletrico.split("Potencia")
        # como o que queremos está na segunda posição, usamos infos_eletrico[1]
        infos += "Potencia " + infos_eletrico[1]
        # adicionamos o que falta
        infos += f"Tipo de carro hibrido: {self.tipo},\n" 
        return infos
    
   