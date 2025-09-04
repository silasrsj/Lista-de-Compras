class Produto:
    def __init__(self, nome, unidade, quantidade, descricao):
        self.__id = 0
        self.__nome = nome
        self.__unidade = unidade
        self.__quantidade = quantidade
        self.__descricao = descricao

    @property
    def id(self):
        return self.__id
    @id.setter
    def id(self, id):
        self.__id = id

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def unidade(self):
        return self.__unidade

    @unidade.setter
    def unidade(self, unidade):
        self.__unidade = unidade

    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, quantidade):
        self.__quantidade = quantidade


    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, descricao):
        self.__descricao = descricao

    def __str__(self):
        return f"""
                {self.__nome} 
                {self.__unidade}                
                {self.__quantidade}
                {self.__descricao} """
