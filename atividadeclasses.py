class Produto():
    def __init__(self, nome, preco, quantidade):
        self._nome = nome
        self._preco = preco
        self._quantidade = quantidade

    def mostrar(self):
        print(f"Produto: {self._nome}, Preço: {self._preco}, Quantidade: {self._quantidade}")

    def vender(self, quantidade):
        self._quantidade = self._quantidade - quantidade
        print(f"Foram vendidos {quantidade} unidades de {self._nome}")

Produto1 = Produto("Teclado", 120, 10)
Produto2 = Produto("Mouse", 60, 15)
Produto3 = Produto("Monitor", 900, 5)

Produto1.mostrar()
Produto2.mostrar()
Produto3.mostrar()

Produto1.vender(2)
Produto2.vender(3)
Produto3.vender(1)