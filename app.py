import threading
import time
import random

TAMANHO_BUFFER = 5
buffer = []

semaforo = threading.Semaphore(1)

def produtor():
    while True:
        item = random.randint(1, 100)
        
        semaforo.acquire()
        
        if len(buffer) < TAMANHO_BUFFER:
            buffer.append(item)
            print(f"[PRODUTOR] Produziu item: {item} | Buffer atual: {buffer}")
        else:
            print("[PRODUTOR] Buffer CHEIO! Tentando produzir, mas aguardando espaço...")
            
        semaforo.release()
        
        time.sleep(random.uniform(0.5, 1.5))

def consumidor():
    while True:
        semaforo.acquire()
        
        if len(buffer) > 0:
            item = buffer.pop(0)
            print(f"[CONSUMIDOR] Consumiu item: {item} | Buffer atual: {buffer}")
        else:
            print("[CONSUMIDOR] Buffer VAZIO! Tentando consumir, mas sem itens disponíveis...")
            
        semaforo.release()
        
        time.sleep(random.uniform(0.7, 1.8))

if __name__ == "__main__":
    print("--- Iniciando Simulação do Produtor-Consumidor ---")
    
    thread_produtor = threading.Thread(target=produtor)
    thread_consumidor = threading.Thread(target=consumidor)
    
    thread_produtor.start()
    thread_consumidor.start()