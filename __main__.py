from classe_criptografia import Credencial

def main():
    try:
        c = Credencial()
        c.senha = input("Digite sua senha (mínimo 8 caracteres): ") # Solicita ao usuário que insira uma senha

        print(c.senha)  # Exibe o hash da senha

        print(c.validar_senha(input("Digite a senha para validação: ")))  # Valida a senha

    except ValueError as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    main()