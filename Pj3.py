class Tarefas:
    def __init__(self):
        self.lista = []

    def adicionar(self, nome, descricao, estado):
        tarefa = {
            "nome": nome,
            "descricao": descricao,
            "estado": estado
        }
        self.lista.append(tarefa)



    def remover(self, nome):
        for tarefa in self.lista:
            if tarefa["nome"] == nome:
                self.lista.remove(tarefa)
                print("Tarefa removida.")
                return
        print("Tarefa não encontrada.")



    def mostrarp(self):
        pendentes = []
        for t in self.lista:
            if t["estado"] == "Pendente":
                pendentes.append(t)

        if not pendentes:
            print("Sem tarefas pendentes.")
            return

        print("\nTarefas Pendentes:")
        for tarefa in pendentes:
            print(f"Nome: {tarefa['nome']}, Descrição: {tarefa['descricao']}")



    def mostrarc(self):
        concluidas = []
        for t in self.lista:
            if t["estado"] == "Concluido":
                concluidas.append(t)

        if not concluidas:
            print("Sem tarefas concluídas.")
            return

        print("\nTarefas Concluídas:")
        for tarefa in concluidas:
            print(f"Nome: {tarefa['nome']}, Descrição: {tarefa['descricao']}")



    def concluir(self, nome):
        for tarefa in self.lista:
            if tarefa["nome"] == nome:
                tarefa["estado"] = "Concluido"
                print("Tarefa atualizada.")
                return
        print("Tarefa não encontrada.")



lista = Tarefas()



while True:
    print("+===================+")
    print("|Adicionar Tarefa: 1|")
    print("|Listar Pendente:  2|")
    print("|Listar Concluido: 3|")
    print("|Remover tarefa:   4|")
    print("|Concluir Tarefa:  5|")
    print("|Sair:             9|")
    print("+===================+")

    n = int(input("Selecionar Opção: "))

    if n == 1:
        nome = input("Adicione uma tarefa: ")
        descricao = input("Descrição da tarefa: ")
        estado = "Pendente"
        lista.adicionar(nome, descricao, estado)

    elif n == 2:
        lista.mostrarp()

    elif n == 3:
        lista.mostrarc()

    elif n == 4:
        nome = input("Nome da tarefa a remover: ")
        lista.remover(nome)
    
    elif n == 5:
        nome = input("Nome da tarefa a concluir: ")
        lista.concluir(nome)

    elif n == 9:
        break