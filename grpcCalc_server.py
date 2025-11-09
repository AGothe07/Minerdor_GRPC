# grpcCalc_server.py
import grpc
from concurrent import futures
import time
import threading
import hashlib
import random

import grpcCalc_pb2
import grpcCalc_pb2_grpc

# Config
PORT = 50051

# Util: checar solução -> conta leading zero bits do SHA-1
def sha1_leading_zero_bits(s: str) -> int:
    h = hashlib.sha1(s.encode()).hexdigest()
    bits = bin(int(h, 16))[2:].zfill(160)
    # conta zeros no começo
    return len(bits) - len(bits.lstrip('0'))

class MinerServicer(grpcCalc_pb2_grpc.MinerServicer):
    def __init__(self):
        # tabela: txid -> {transactionID, challenge, solution, winner}
        self.lock = threading.Lock()
        self.table = {}
        self.next_txid = 0
        # ao iniciar gera txid 0
        self._new_transaction()

    def _new_transaction(self):
        with self.lock:
            tx = self.next_txid
            # genere desafio entre 1 e 20
            challenge = random.randint(1, 20)
            self.table[tx] = {
                "TransactionID": tx,
                "Challenge": challenge,
                "Solution": "",
                "Winner": -1
            }
            self.next_txid += 1
            print(f"[SERVER] New transaction {tx} with challenge {challenge}")

    def getTransactionID(self, request, context):
        with self.lock:
            # retorna o txid atual que ainda possui desafio pendente (o menor com Winner == -1)
            for txid in sorted(self.table.keys()):
                if self.table[txid]["Winner"] == -1:
                    return grpcCalc_pb2.Int32(value=txid)
            # se nenhum pendente, cria novo e retorna
            self._new_transaction()
            return grpcCalc_pb2.Int32(value=self.next_txid - 1)

    def getChallenge(self, request, context):
        txid = request.transactionID
        with self.lock:
            if txid not in self.table:
                return grpcCalc_pb2.ChallengeResponse(challenge=-1)
            return grpcCalc_pb2.ChallengeResponse(challenge=self.table[txid]["Challenge"])

    def getTransactionStatus(self, request, context):
        txid = request.transactionID
        with self.lock:
            if txid not in self.table:
                return grpcCalc_pb2.StatusResponse(status=-1)
            status = 0 if self.table[txid]["Winner"] != -1 else 1
            return grpcCalc_pb2.StatusResponse(status=status)

    def submitChallenge(self, request, context):
        txid = request.transactionID
        clientid = request.clientID
        sol = request.solution

        should_create_new = False

        with self.lock:
            if txid not in self.table:
                return grpcCalc_pb2.SubmitResponse(result=-1)
            if self.table[txid]["Winner"] != -1:
                return grpcCalc_pb2.SubmitResponse(result=2)  # já resolvido

            challenge = self.table[txid]["Challenge"]
            leading = sha1_leading_zero_bits(sol)

            if leading >= challenge:
                # solução válida
                self.table[txid]["Solution"] = sol
                self.table[txid]["Winner"] = clientid
                print(f"[SERVER] Transaction {txid} solved by client {clientid} (sol='{sol}')")
                should_create_new = True
                result = 1
            else:
                result = 0

        # ✅ Fora do lock — evita travar
        if should_create_new:
            self._new_transaction()

        return grpcCalc_pb2.SubmitResponse(result=result)



    def getWinner(self, request, context):
        txid = request.transactionID
        with self.lock:
            if txid not in self.table:
                return grpcCalc_pb2.WinnerResponse(clientID=-1)
            winner = self.table[txid]["Winner"]
            # conforme enunciado: retorna 0 se ainda não tem vencedor
            if winner == -1:
                return grpcCalc_pb2.WinnerResponse(clientID=0)
            return grpcCalc_pb2.WinnerResponse(clientID=winner)

    def getSolution(self, request, context):
        txid = request.transactionID
        with self.lock:
            if txid not in self.table:
                return grpcCalc_pb2.SolutionStruct(status=-1, solution="", challenge=-1)
            entry = self.table[txid]
            status = 0 if entry["Winner"] != -1 else 1
            return grpcCalc_pb2.SolutionStruct(status=status,
                                               solution=entry["Solution"],
                                               challenge=entry["Challenge"])


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    grpcCalc_pb2_grpc.add_MinerServicer_to_server(MinerServicer(), server)
    server.add_insecure_port(f'[::]:{PORT}')
    server.start()
    print(f"[SERVER] gRPC Miner running on port {PORT}")
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("[SERVER] Shutting down...")
        server.stop(0)

if __name__ == '__main__':
    serve()
