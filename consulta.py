
class Consulta:
    def __init__(self, cliente, animal, data_hora):
        self.cliente = cliente
        self.animal = animal
        self.data_hora = data_hora
        self.status = "Agendada"
        self.observacoes = ""

    def concluir(self, obs):
        self.status = "Concluida"
        self.observacoes = obs
        self.animal.historico.append(f"{self.data_hora.strftime('%d/%m/%Y %H:%M')} - {obs}")

    def cancelar(self):
        self.status = "Cancelada"
