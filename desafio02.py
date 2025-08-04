from datetime import datetime
from abc import ABC, abstractmethod
from __future__ import annotations # com essa anotação, eu não preciso mais do 'Conta' do Forward Reference, só ir direto, pique Java
from typing import List
# separar por classes
# classe Conta, Cliente
# conta = saldo, numero, agencia, cliente e histórico, todos PRIVADOS. 4 métodos: saldo, nova_conta, sacar, depositar (devolve bool)
# cliente = endereco, contas, realizar_transacao(conta, transacao) e adicionar_conta(conta). Atributos privados tbm
# PessoaFisica é filha de cliente (cpf, nome e data_nascimento(date))
# contaCorrente é filha de Conta (mais 2 atributos, limite e limite_saques, protecteds)
# Historico tem um método - adicionar_transacao(transacao:Transacao)
# transacao é uma interface, que tem o método registrar(conta:Conta)
# duas classes implementam transacao, deposito e saque, ambas tem o artibuto valor

# Type Hint... o que é? é uma feature, pra anotar o tipo de dado daquela variável, um parâmetro da função ou o retorno dela
# exemplo... idade : int ou def(*num : float) -> bool
# mas ele não vai quebrar o código caso isso não seja obedecido, é uma convenção :D

class Transacao(ABC): #finalizado, ele só é uma interface
    
    @property
    @abstractmethod
    def valor(self) -> float:
        pass 
    # se eu to forçando todas as outras a terem esses métodos, faz sentido eu implementar de forma individual
    @abstractmethod
    def registrar(self, conta : Conta):
        pass 

class Deposito(Transacao):
    def __init__(self, valor : float):
        self._valor = valor
        
    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta: 'Conta') -> None:
        conta.depositar(self.valor)
    
class Saque(Transacao):
    def __init__(self, valor : float):
        self._valor = valor
    
    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta : Conta) -> None:
        conta.sacar(self.valor)

class Historico:
    def __init__(self):
        self._transacoes: List[Transacao] = [] # Type Hint, to falando que transacoes é uma lista que guarda variaveis do tipo transacao
        # e claro, inicializando ela como vazia
        
    @property
    def transacoes(self) -> List[Transacao]:
        return self._transacoes
    
    def adicionar_transacao(self, transacao : Transacao) -> None:
        self._transacoes.append(transacao)
        print(f"-> Histórico: Transação '{transacao.__class__.__name__}' adicionada com sucesso.")
        

class Cliente:
    def __init__(self, endereco):
        self._endereco = endereco
        self._contas: List[Conta] = []
    
    def __str__(self):
        return f"{self.__class__.__name__} : {', '.join([f"{chave} = {valor}" for chave, valor in self.__dict__.items()])}"
    
    def realizar_transacao(self, conta : 'Conta', transacao : Transacao):
        if not isinstance(conta, Conta) or not isinstance(transacao, Transacao):
            print("Erro! Classes não identificadas")
            return None

        if conta in self._contas:
            transacao.registrar(conta)
        else:
            print("Trasação negada")
        
    def adicionar_conta(self, conta : 'Conta'):
        print(f"Conta {conta._numero} adicionada ao cliente.")
        self._contas.append(conta)
    # método de associação pra que o cliente tenha guardado varias contas nele e tals
    
    #'Conta' por conta de uma forward reference, o python le o arquivo de cima pra baixo
        # Forward Reference é tipo... explicar pro código que mais tarde ele vai ver a classe ou o tipo
        # por que ele ainda não sabe o que é 
        # Existe o from __future__ import annotations, que você não se preocupa com classes não declaradas ainda, é moderno
        
class PessoaFisica(Cliente):
    def __init__(self, endereco, nome, data, cpf):
        super().__init__(endereco=endereco)
        self._nome = nome
        self._data = data
        self._cpf = cpf # a ideia eu acho q é só instanciar PessoaFisica e ContaCorrente, só as classes filhos
        
    @property
    def cpf(self):
        return self._cpf
    
    @property
    def nome(self):
        return self._nome
    
    @classmethod
    def criar_cliente(cls, clientes_existentes):
        print("\n--- Cadastro de Novo Cliente ---")
        cpf_input = input("Digite seu CPF (somente números): ").strip()
        cpf = ''.join(filter(str.isdigit, cpf_input)) 

         # o str.isdigit identifica se tem digito em cpf, exemplo "1" = True, "." = False
         # ele elimina o que não for dígito 
         # o filter funciona como um organizador, ele primeiro precisa de uma função regra e depois de alguma sequência
         # o filter vai dar uma lista assim [ '1', '2', '3', '4'...]
         # o join ele tá pegando os espaços e juntando a lista em uma string, ficando tipo um "12345678910"
        if len(cpf) != 11:
            print("CPF inválido! Deve conter 11 dígitos numéricos.")
            return None 

        for cliente in clientes_existentes:
            if cliente._cpf == cpf:
                print("Erro. CPF já cadastrado!.")
                return None
            
        cpf_formatado = f"{cpf[0:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}" 

        data_nascimento_str = input("Digite a sua data de nascimento no formato DD/MM/AAAA: ").strip()
        try:
            data_nascimento = datetime.strptime(data_nascimento_str, "%d/%m/%Y").date()
            hoje = datetime.now().date()
            idade = hoje.year - data_nascimento.year - ((hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day))
            if idade < 18:
                print("Usuário menor de 18 anos. Cadastro não permitido.")
                return None
        except ValueError: # tratamento de erro
            print("Formato de data inválido! Use DD/MM/AAAA.")
            return None

        nome = input("Digite o seu nome inteiro: ").strip()
        endereco = input("Digite seu CEP: ")
        
        print("\n ===== USUÁRIO CRIADO COM SUCESSO ===== \n")
        return cls(nome=nome, data_nascimento=data_nascimento, endereco=endereco, cpf=cpf_formatado)
    
class Conta:
    _numero_conta_atual = 0
    
    def __init__(self, cliente : Cliente, numero : int):
        self._saldo = 0.0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico() # quando uma conta é criada, cada uma tem seu próprio histórico, é uma instância dela
        
    def __str__(self):
        return f"{self.__class__.__name__} : {', '.join([f"{chave} = {valor}" for chave, valor in self.__dict__.items()])}"
    
    @classmethod # criação alternativa
    def nova_conta(cls, cliente):
        cls._numero_conta_atual += 1
        return cls(cliente = cliente, numero = cls._numero_conta_atual)
    # ele é autoincrementado toda vez que um objeto é instanciado, por isso um classmethod
    # é bom sempre usar os classmethod pra criar
    
    @property #getter
    def saldo(self):
        return self._saldo
    
    @property #getter
    def numero(self):
        return self._numero
    
    @property #getter
    def historico(self):
        return self._historico
    
    def sacar(self, valor : float) -> bool: # Type Hints (dicas)
        if self.saldo < valor or valor <= 0:
            print("Saque inválido, saldo da conta indisponível")
            return False
        else:
            print(f"Saque de R${valor:.2f} efetuado com sucesso!")
            self.saldo -= valor
            self._saques += 1
            self.historico.adicionar_transacao(Saque(valor))
            return True
    
    def depositar(self, valor : float) -> bool:
        if valor >= 0:
            print(f"Depósito de R${valor:.2f} efetuado com sucesso!")
            self._saldo += valor
            self.historico.adicionar_transacao(Deposito(valor))
            return True
        else:
            print("Depósito inválido, digite um valor verdadeiro")
            return False
        
class ContaCorrente(Conta):
    def __init__(self, cliente, numero, limite_valor_saque=500, limite_saques=3):
        super().__init__(cliente, numero)
        self._limite_valor_saque = limite_valor_saque
        self._limite_saques = limite_saques
        self._numero_saques_feitos = 0
        
    def sacar(self, valor : float) -> bool:
        if valor > self._limite_valor_saque:
            print("Erro! Você atingiu o Limite de Valor em um saque único")
            return False
        if self._numero_saques_feitos == self._limite_saques:
            print("Erro. Você deverá esperar 24h até poder sacar novamente")
            return False
        
        sucesso = super().sacar(valor)
        
        if sucesso:
            print(f"Saque de Conta Corrente Nº{self.numero} realizado. Saque de: R${valor}")
            self._numero_saques_feitos +=1
            return True
        
        return False        

def filtrar_cliente_por_cpf(cpf: str, clientes: List[PessoaFisica]) -> PessoaFisica | None:
    # Busca um cliente na lista pelo CPF. Retorna o objeto ou None
    clientes_filtrados = [cliente for cliente in clientes if cliente.cpf == cpf] # para cada cliente em clientes
    return clientes_filtrados[0] if clientes_filtrados else None # retorna o primeiro que achar se existir, senão retorna nada

def buscar_conta_por_numero(numero: int, contas: List[Conta]) -> Conta | None:
    # Busca uma conta na lista pelo número. Retorna o objeto ou None
    contas_filtradas = [conta for conta in contas if conta.numero == numero]
    return contas_filtradas[0] if contas_filtradas else None

def exibir_extrato(conta: Conta):
    print("\n================ EXTRATO ================")
    print(f"Conta: {conta.numero} | Titular: {conta._cliente.nome}")
    print("-----------------------------------------")
    
    transacoes = conta.historico.transacoes
    if not transacoes:
        print(" Não foram realizadas movimentações.")
    else:
        for transacao in transacoes:
            print(f"- {transacao.__class__.__name__}:\tR$ {transacao.valor:.2f}")
            
    print(f"\nSaldo Final: R$ {conta.saldo:.2f}")
    print("==========================================")


def main():
    clientes : List[PessoaFisica] = []
    contas : List[ContaCorrente] = [] #listas com tipos específicos
    
    menu = """
    MENU 
    [1] Criar Novo Cliente
    [2] Criar Nova Conta Corrente
    [3] Depositar
    [4] Sacar
    [5] Exibir Extrato
    [6] Listar Contas
    [7] Sair

    ==> """
    # usa o Init quando os dados estiverem prontos, usa o classmethod quando tem validação ou os dados vierem meio tortos
    # Init = engine level, dados prontos || ClassMethod = UI-Level, interação com o usuário, uma tela de criação
    while True:
        opcao = input(menu)
        
        if opcao == 1: # criar cliente
            novo_cliente = PessoaFisica.criar_cliente(clientes)
            if novo_cliente:
                clientes.append(novo_cliente)
                
        elif opcao == 2: # criar conta
            cpf = input("Digite o cpf do cliente para criar uma nova conta").strip()
            cliente = filtrar_cliente_por_cpf(cpf=cpf, clientes=clientes)
            
            if cliente:
                conta = ContaCorrente.nova_conta(cliente)
                contas.append(conta)
                cliente.adicionar_conta(conta) # associa a conta ao cliente, colocando na lista dele
                print(f" Conta Corrente Nº {conta.numero} criada para {cliente.nome}!")
            else:
                print(" Não foi possível criar a conta, erro. ")
                
        elif opcao == 3: # depositar
            num_conta = int(input(" Digite o número da conta que deseja depositar: "))
            conta = buscar_conta_por_numero(num_conta, contas)
            
            if conta:
                valor = float(input(" Digite o valor que deseja depositar : R$ "))
                conta.depositar(valor)
            else:
                print(" Conta não encontrada :(")
                
        elif opcao == 4: # sacar
            num_conta = int(input(" Digite o número da conta que deseja sacar: "))
            conta = buscar_conta_por_numero(num_conta, contas)
            
            if conta:
                valor = float(input(" Digite o valor que deseja sacar: R$: "))
                conta.sacar(valor)
            else:
                print(" Conta não encontrada")
                
        elif opcao == 5: # extrato
            num_conta = int(input("Digite o número da conta que deseja ver o extrato: "))
            conta = buscar_conta_por_numero(num_conta, contas)
            
            if conta:
                exibir_extrato(conta)
            else:
                print(" Conta não encontrada")
        elif opcao == 6: # listar contas
            print("\n ---- Lista de Contas Registradas")
            if not contas:
                print(" Não há nenhuma conta registrada no nosso sistema")
            for conta in contas:
                print(f" Ag: {conta._agencia} | CC: {conta.numero} | Titular: {conta._cliente.nome} | Saldo: R$ {conta.saldo:.2f}")
            print("------------------------------------")
        
        elif opcao == "7":
            print("\n Obrigado por usar nossos sistema! ")
            break

        else:
            print(" Opção inválida. Tente novamente.")
            
        