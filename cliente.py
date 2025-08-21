class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf
        self.animais = []

    def adicionar_animal(self, animal):
        self.animais.append(animal)
