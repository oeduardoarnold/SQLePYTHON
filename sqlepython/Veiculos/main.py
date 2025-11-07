from app.models.veiculo import Veiculo
from app.models.moto import Moto
from app.models.carro_combustao import CarroCombustao
from app.models.carro_eletrico import CarroEletrico
from app.models.carro_hibrido import CarroHibrido

h6 = CarroHibrido(marca="GWM",
                    modelo="h6",
                    cor="Preto",
                    n_portas=4,
                    volume_motor=1.5,
                    n_cilindros=4,
                    volume_tanque=30,
                    volume_total_tanque=50,
                    capacidade_bateria=100,
                    carga_bateria=90,
                    n_motores=1,
                    potencia_motor=204,
                    tipo="plug-in")

correto = False
while not correto:
    ano = input("Digite o ano: ")
    correto = h6.set_ano(ano)
    
correto = False
while not correto:
    placa = input("Digite a placa: ")
    correto = h6.set_placa(placa)



print(h6.exibir_informacoes())
# acessa o método da classe CarroCombustao
h6.abastecer(10)
# Também acessa o método da classe CarroCombustao
h6.recarregar(5)
print(h6.exibir_informacoes())



# byd = CarroEletrico(marca="BYD",
#                     modelo="Han",
#                     ano=2020,
#                     cor="Preto",
#                     placa="ABC-1234",
#                     n_portas=4,
#                     capacidade_bateria=100,
#                     carga_bateria=90,
#                     n_motores=1,
#                     potencia_motor=204)

# print(byd.exibir_informacoes())

# uno = CarroCombustao(marca = "FIAT",
#                      modelo = "UNO MILLE",
#                      ano = 1999,
#                      cor = "Branco",
#                      placa = "IAA-1234",
#                      volume_motor = 1.0,
#                      n_portas = 2,
#                      n_cilindros = 4,
#                      volume_tanque = 5,
#                      volume_total_tanque = 50)

# print(uno.exibir_informacoes())







# corolla = Veiculo(modelo = "Corolla",
#                   marca = "Toyota",
#                   ano = 2020,
#                   cor = "Prata",
#                   placa = "III1B34")

# print(corolla.exibir_informacoes())

# cg125 = Moto(modelo="CG 124", marca="Honda", ano=1982,
#              cor="Amarela", placa="III-1234", cilindradas=125,
#              n_cilindros=1, tipo_motor="4 tempos", 
#              tipo_partida="mecânica")

# print(cg125.exibir_informacoes())