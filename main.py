import requests


def consultar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:

        response = requests.get(url)
        data = response.json()

        if "erro" in data:
            print(f"\n[!] CEP {cep} não encontrado.")
        else:
            print("\n--- ENDEREÇO ENCONTRADO ---")
            print(f"CEP:        {data['cep']}")
            print(f"Logradouro: {data['logradouro']}")
            print(f"Bairro:     {data['bairro']}")
            print(f"Cidade/UF:  {data['localidade']}/{data['uf']}")
            print("--------------------------")

    except Exception as e:
        print(f"Erro na consulta: {e}")


if __name__ == "__main__":
    print("=== CONSULTA VIACEP ===")
    meu_cep = input("Digite o CEP (apenas números): ")

    if len(meu_cep) == 8:
        consultar_cep(meu_cep)
    else:
        print("CEP inválido! O CEP deve conter 8 dígitos.")
