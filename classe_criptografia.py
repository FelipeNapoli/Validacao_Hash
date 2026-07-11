from hashlib import sha256

class Credencial:
    def __init__(self):
        self.__hash = None

    @property
    def senha(self):
        return self.__hash

    @senha.setter
    def senha(self, senha):
        if not 0 >= len(senha) <= 8:
            self.__hash = sha256(senha.encode('utf-8')).hexdigest()
        
        else:
            raise ValueError("Senha precisa conter pelo menos 8 caracteres.")

    def validar_senha(self, valor):
        if self.__hash is None:
            raise ValueError("Senha não definida.")

        else:
            if self.__hash == sha256(valor.encode('utf-8')).hexdigest():
                
                print("Senha válida!")
                return f"True"            
            
            else:

                print("Senha inválida!")
                return f"False"