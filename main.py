def boas_vindas(nome):
    """Função que exibe uma mensagem de boas-vindas personalizada."""
    print(f"Bem-vindo(a), {nome}!")
    print("Estamos felizes em ter você aqui.")

# Exemplo de uso
if __name__ == "__main__":
    usuario = input("Qual é o seu nome? ")
    boas_vindas(usuario)