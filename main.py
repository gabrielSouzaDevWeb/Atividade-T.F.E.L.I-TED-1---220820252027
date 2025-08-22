def get_altura():
    while True:
        altura = input("Qual a sua altura em centímetros? (Ex: 180 para 1 metro e 80 centimetros): ")
        try:
            altura_float = int(altura)
            if altura_float > 0:
                return altura_float
            else:
                print("Altura deve ser positiva.")
        except ValueError:
            print("Não é uma altura válida.")

def get_genero():
    while True:
        genero = input("Qual o seu gênero? (M)asculino (F)eminino: ").strip().upper()
        if genero in ("M", "F"):
            return genero
        print("Digite um gênero válido.")

def add_outra():
    while True:
        resp = input("Adicionar outra pessoa? (Y)es or (N)o: ").strip().upper()
        if resp in ("Y", "N"):
            return resp == "Y"
        print("Opção inválida.")

def calcular_media(lista):
    return sum(lista) / len(lista) if lista else 0

def main():
    generoMAltura = []
    generoFAltura = []

    while True:
        genero = get_genero()
        altura = get_altura()

        if genero == "M":
            generoMAltura.append(altura)
        else:
            generoFAltura.append(altura)

        if not add_outra():
            break

    mediaM = calcular_media(generoMAltura)
    mediaF = calcular_media(generoFAltura)

    print(f"A média de altura do gênero masculino é: {mediaM:.2f} centímetros")
    print(f"A média de altura do gênero feminino é: {mediaF:.2f} centímetros")

if __name__ == "__main__":
    main()
