import threading
import time
import random

# Memória compartilhada
estoque = 10

# Lock para sincronização
lock = threading.Lock()

def vender(nome):
    global estoque

    for i in range(5):
        time.sleep(random.uniform(1, 2))

        lock.acquire()

        if estoque > 0:
            estoque -= 1
            print(f"{nome} vendeu 1 produto | Estoque restante: {estoque}")
        else:
            print(f"{nome} tentou vender, mas estoque vazio!")

        lock.release()

def repor():
    global estoque

    for i in range(3):
        time.sleep(random.uniform(1, 2))

        lock.acquire()

        estoque += 2
        print(f"Fornecedor repôs 2 produtos | Estoque atual: {estoque}")

        lock.release()

# Criando threads
thread_venda1 = threading.Thread(target=vender, args=("Caixa 1",))
thread_venda2 = threading.Thread(target=vender, args=("Caixa 2",))
thread_reposicao = threading.Thread(target=repor)

# Iniciando threads
thread_venda1.start()
thread_venda2.start()
thread_reposicao.start()

# Esperando finalizar
thread_venda1.join()
thread_venda2.join()
thread_reposicao.join()

print("\nSistema finalizado!")
print(f"Estoque final: {estoque}")