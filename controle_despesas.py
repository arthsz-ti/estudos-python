class Despesas:
    def __init__(self, descricao, categoria, valor):
        self.descricao = descricao
        self.categoria = categoria
        self.valor = valor

class ControleDespesas:
    def __init__(self):
        self.despesas = []
    
    def adicionar_despesa(self, despesa):
        self.despesas.append(despesa)
        print("Item adicionado com sucesso!")
    
    def listar_despesas(self):
        if self.despesas:
            for index, despesa in enumerate(self.despesas, start=1):
                print(f"{index} - Descrição: {despesa.descricao}")
                print(f"   Categoria: {despesa.categoria}")
                print(f"   Valor: R$ {despesa.valor:.2f}")
                print("-" * 30)
        else:
            print("Nenhuma despesa registrada.")

if __name__ == "__main__":
    controle = ControleDespesas()
    while True:
        print("\n1 - Adicionar Despesa")
        print("2 - Listar Despesas")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            descricao = input("Digite a descrição da despesa: ")
            categoria = input("Digite a categoria da despesa: ")
            
            try:
                valor = float(input("Digite o valor da despesa (apenas números): "))
                despesa = Despesas(descricao, categoria, valor)
                controle.adicionar_despesa(despesa)
            except ValueError:
                print("Erro: O valor da despesa deve ser um número. Tente novamente.")
        
        elif opcao == "2":
            controle.listar_despesas()
        
        elif opcao == "0":
            print("Saindo do programa...")
            break
        
        else:
            print("Opção inválida. Tente novamente.")
