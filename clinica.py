from consulta import Consulta

class ClinicaVeterinaria:
    def __init__(self):
        self.clientes = []
        self.consultas = []

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def agendar_consulta(self, cliente, animal, data_hora):
        consulta = Consulta(cliente, animal, data_hora)
        self.consultas.append(consulta)
        return consulta

