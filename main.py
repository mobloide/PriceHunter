
def apresentacao():
    print("=" * 30)
    print("BEM-VINDO AO PRICEHUNTER")
    print("=" * 30)

def mostrar_produto(produto):
    print(f"Você está pesquisando {produto}")

def validar_produto(produto):
    return produto != ""

def buscar_precos(produto):
    print(f"Buscando preços para: {produto}")

def main():
    apresentacao()

    while True:
        while True:
            produto = input("Qual produto deseja pesquisar? ").strip()
            if not validar_produto(produto):
                print("Você precisa digitar o nome do produto!")
            else:
                mostrar_produto(produto)
                break

        while True:
            continuar = input("Deseja pesquisar outro produto? (S/N) ").strip().upper()[0]
            if continuar == "S" or continuar == "N":
                break
            else:
                print("Opção inválida! Digite S ou N.")
            
        if continuar == "N":
            print("Obrigado por utilizar o PriceHunter!")
            break

main()