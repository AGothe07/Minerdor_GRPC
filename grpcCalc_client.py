# grpcCalc_client.py
import grpc
import sys
import threading
import time
import random
import grpcCalc_pb2
import grpcCalc_pb2_grpc

# Parâmetros
DEFAULT_SERVER = "localhost:50051"

def menu():
    print("\nMenu:")
    print("1 - getTransactionID")
    print("2 - getChallenge")
    print("3 - getTransactionStatus")
    print("4 - getWinner")
    print("5 - getSolution")
    print("6 - mine")
    print("0 - sair")

def mine_procedure(stub, clientid, threads_count=4, timeout=None):
    # 1. buscar txid atual
    txid = stub.getTransactionID(grpcCalc_pb2.Empty()).value
    print(f"[CLIENT] Current transactionID: {txid}")

    # 2. buscar challenge
    challenge = stub.getChallenge(grpcCalc_pb2.ChallengeRequest(transactionID=txid)).challenge
    if challenge == -1:
        print("[CLIENT] transactionID inválida.")
        return
    print(f"[CLIENT] Challenge (leading zero bits required): {challenge}")

    # 3. procurar solução localmente (multithread)
    stop_event = threading.Event()
    result = {"solution": None}

    def worker(thread_idx):
        nonce = random.randint(0, 1<<30)  # começo aleatório
        while not stop_event.is_set():
            candidate = f"{clientid}-{txid}-{nonce}"
            h = __import__("hashlib").sha1(candidate.encode()).hexdigest()
            bits = bin(int(h, 16))[2:].zfill(160)
            leading = len(bits) - len(bits.lstrip('0'))
            if leading >= challenge:
                result["solution"] = candidate
                stop_event.set()
                return
            nonce += 1

    threads = []
    for i in range(threads_count):
        t = threading.Thread(target=worker, args=(i,), daemon=True)
        t.start()
        threads.append(t)

    start = time.time()
    # optional timeout
    while not stop_event.is_set():
        time.sleep(0.2)
        if timeout and (time.time()-start) > timeout:
            print("[CLIENT] Time out sem encontrar solução.")
            stop_event.set()
            break

    for t in threads:
        t.join(timeout=0.1)

    sol = result["solution"]
    if not sol:
        print("[CLIENT] Nenhuma solução encontrada.")
        return

    # 4. imprimir solução local
    print(f"[CLIENT] Solução encontrada: '{sol}'")

    # 5. submeter solução
    resp = stub.submitChallenge(grpcCalc_pb2.SubmitRequest(transactionID=txid, clientID=clientid, solution=sol))

    # ✅ Correção 1: Mostrar resultado bruto retornado pelo servidor
    print(f"[CLIENT] Resposta do servidor: result={resp.result}")

    # 6. imprimir resposta amigável
    if resp.result == 1:
        print("[CLIENT] Solução válida! Você é o vencedor dessa transação.")
    elif resp.result == 0:
        print("[CLIENT] Solução inválida.")
    elif resp.result == 2:
        print("[CLIENT] Desafio já foi solucionado por outro.")
    elif resp.result == -1:
        print("[CLIENT] transactionID inválida.")

    # ✅ Correção 2: garantir retorno ao menu
    print("\n[CLIENT] Mineração finalizada. Voltando ao menu...\n")

def repl(stub, clientid):
    while True:
        menu()
        opt = input("Escolha: ").strip()
        if opt == "0":
            break
        if opt == "1":
            txid = stub.getTransactionID(grpcCalc_pb2.Empty()).value
            print("TransactionID atual:", txid)
        elif opt == "2":
            tx = int(input("transactionID: "))
            res = stub.getChallenge(grpcCalc_pb2.ChallengeRequest(transactionID=tx)).challenge
            print("Challenge:", res)
        elif opt == "3":
            tx = int(input("transactionID: "))
            res = stub.getTransactionStatus(grpcCalc_pb2.ChallengeRequest(transactionID=tx)).status
            print("Status:", res, "(0=resolvido,1=pendente,-1=inválido)")
        elif opt == "4":
            tx = int(input("transactionID: "))
            res = stub.getWinner(grpcCalc_pb2.ChallengeRequest(transactionID=tx)).clientID
            print("Winner clientID:", res)
        elif opt == "5":
            tx = int(input("transactionID: "))
            s = stub.getSolution(grpcCalc_pb2.ChallengeRequest(transactionID=tx))
            print("SolutionStruct -> status:", s.status, "solution:", s.solution, "challenge:", s.challenge)
        elif opt == "6":
            threads = input("Número de threads (default 4): ").strip()
            try:
                tcount = int(threads) if threads else 4
            except:
                tcount = 4
            timeout = input("Timeout em segundos (0 = sem timeout): ").strip()
            try:
                tout = float(timeout) if timeout and float(timeout) > 0 else None
            except:
                tout = None
            mine_procedure(stub, clientid, threads_count=tcount, timeout=tout)
        else:
            print("Opção inválida.")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: python grpcCalc_client.py <server_host:port> <clientID>")
        print("Exemplo: python grpcCalc_client.py localhost:50051 42")
        sys.exit(1)
    target = sys.argv[1]
    client_id = int(sys.argv[2])

    channel = grpc.insecure_channel(target)
    stub = grpcCalc_pb2_grpc.MinerStub(channel)
    print(f"[CLIENT] Conectado a {target} como clientID={client_id}")
    repl(stub, client_id)
