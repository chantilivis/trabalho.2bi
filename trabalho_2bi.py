class Veiculo:
    def _init_(self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def calcular_imposto(self):
        return self.preco * 0.10


class Carro(Veiculo):
    def _init_(self, modelo, ano, preco, marca):
        super()._init_(modelo, ano, preco)
        self.marca = marca

    def desconto(self):
        return self.preco * 0.05


class Moto(Veiculo):
    def _init_(self, modelo, ano, preco, cilindrada):
        super()._init_(modelo, ano, preco)
        self.cilindrada = cilindrada

    def calcular_imposto(self):
        return self.preco * 0.05


carro = Carro("Millennium Falcon", 1977, 1000000, "Han Solo")
moto = Moto("Speeder Bike", 1983, 50000, 750)

print("=== Veículos Star Wars ===")

print("\nCarro:")
print("Modelo:", carro.modelo)
print("Ano:", carro.ano)
print("Marca:", carro.marca)
print("Imposto:", carro.calcular_imposto())
print("Desconto:", carro.desconto())

print("\nMoto:")
print("Modelo:", moto.modelo)
print("Ano:", moto.ano)
print("Cilindrada:", moto.cilindrada)
print("Imposto:", moto.calcular_imposto())