import random
import time

class Heap:
    def __init__(self):
        self.heap = []

    def inserir(self, processo):
        self.heap.append(processo)
        self.subir(len(self.heap) - 1)

    def remover(self):
        if len(self.heap) == 1:
            return self.heap.pop()

        raiz = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.descer(0)

        return raiz

    def subir(self, index):
        while index > 0:
            pai = (index - 1) // 2

            if self.heap[index]["burst"] < self.heap[pai]["burst"]:
                self.heap[index], self.heap[pai] = self.heap[pai], self.heap[index]

                index = pai
            else:
                break

    def descer(self, index):
        tamanho = len(self.heap)

        while True:
            menor = index
            esquerda = 2 * index + 1
            direita = 2 * index + 2

            if (esquerda < tamanho and self.heap[esquerda]["burst"] < self.heap[menor]["burst"]):
                menor = esquerda

            if (direita < tamanho and self.heap[direita]["burst"] < self.heap[menor]["burst"]):
                menor = direita

            if menor == index:
                break

            self.heap[index], self.heap[menor] = self.heap[menor], self.heap[index]
            index = menor


processos = []

for i in range(10):
    processos.append({
        "nome": f"P{i+1}",
        "burst": random.randint(9, 15),
        "estado": "Nova"
    })

ready_queue = Heap()
waiting_queue = Heap()

quantum = 3
terminados = []
ciclo = 1

for p in processos:
    p["estado"] = "Pronta"
    ready_queue.inserir(p)


while len(ready_queue.heap) > 0:

    processo = ready_queue.remover()
    processo["estado"] = "Executando"

    print("=" * 50)
    print("Ciclo:", ciclo)
    print("Executando:", processo["nome"])

    time.sleep(1)
    
    processo["burst"] -= quantum

    if processo["burst"] <= 0:
        processo["estado"] = "Terminada"
        terminados.append(processo["nome"])
    else:
        processo["estado"] = "Suspensa"
        waiting_queue.inserir(processo)

    print("Ready Queue:",[p["nome"] + f"({p['burst']})"for p in ready_queue.heap])
    print("Waiting Queue:",[p["nome"] + f"({p['burst']})" for p in waiting_queue.heap])
    print("Terminados:", terminados)

    if len(waiting_queue.heap) > 0:
        p = waiting_queue.remover()
        p["estado"] = "Pronta"
        ready_queue.inserir(p)

    ciclo += 1

print("\nTodos os processos terminaram!")