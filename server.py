import grpc
from concurrent import futures
import time
import hashlib
import random

import miner_pb2
import miner_pb2_grpc

# ----- Classe que implementa o serviço -----
class MineradorServicer(miner_pb2_grpc.MineradorServicer):
    def __init__(self):
        # Tabela de transações
        self.transactions = [{
            "transactionID": 0,
            "challenge": random.randint(1, 20),
            "solution": "",
            "winner": -1
        }]

    def GetTransactionID(self, request, context):
        # Retorna o ID da transação atual (ainda sem solução)
        for t in self.transactions:
            if t["winner"] == -1:
                return miner_pb2.TransactionID(id=t["transactionID"])
        # Se todas resolvidas, cria uma nova
        new_id = len(self.transactions)
        new_challenge = random.randint(1, 20)
        self.transactions.append({
            "transactionID": new_id,
            "challenge": new_challenge,
            "solution": "",
            "winner": -1
        })
        return miner_pb2.TransactionID(id=new_id)

    def GetChallenge(self, request, context):
        for t in self.transactions:
            if t["transactionID"] == request.id:
                return miner_pb2.Challenge(transactionID=t["transactionID"], challengeValue=t["challenge"])
        return miner_pb2.Challenge(transactionID=-1, challengeValue=-1)

    def GetTransactionStatus(self, request, context):
        for t in self.transactions:
            if t["transactionID"] == request.id:
                status = 1 if t["winner"] == -1 else 0
                return miner_pb2.Status(code=status)
        return miner_pb2.Status(code=-1)

    def SubmitChallenge(self, request, context):
        for t in self.transactions:
            if t["transactionID"] == request.transactionID:
                if t["winner"] != -1:
                    return miner_pb2.SubmitResponse(result=2)

                # Geração do hash SHA-1 e verificação
                hash_value = hashlib.sha1(request.solution.encode()).hexdigest()
                # Critério simples: desafio vencido se hash começa com N zeros, onde N = challenge
                if hash_value.startswith("0" * (t["challenge"] // 2)):  # quanto maior o challenge, mais difícil
                    t["solution"] = request.solution
                    t["winner"] = request.clientID
                    return miner_pb2.SubmitResponse(result=1)
                else:
                    return miner_pb2.SubmitResponse(result=0)
        return miner_pb2.SubmitResponse(result=-1)

    def GetWinner(self, request, context):
        for t in self.transactions:
            if t["transactionID"] == request.id:
                return miner_pb2.Winner(clientID=t["winner"])
        return miner_pb2.Winner(clientID=-1)

    def GetSolution(self, request, context):
        for t in self.transactions:
            if t["transactionID"] == request.id:
                status = 1 if t["winner"] == -1 else 0
                return miner_pb2.SolutionData(
                    transactionID=t["transactionID"],
                    status=status,
                    solution=t["solution"],
                    challenge=t["challenge"]
                )
        return miner_pb2.SolutionData(transactionID=-1, status=-1, solution="", challenge=-1)


# ----- Configuração do servidor -----
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    miner_pb2_grpc.add_MineradorServicer_to_server(MineradorServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("🚀 Servidor RPC rodando na porta 50051...")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == '__main__':
    serve()
