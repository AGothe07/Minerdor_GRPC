import grpc
import miner_pb2
import miner_pb2_grpc
import hashlib
import random
import string
import time


def minerar(challenge_value):
    """Gera soluções até encontrar uma hash que atenda ao desafio."""
    print(f"⛏️  Minerando... Desafio: {challenge_value}")
    while True:
        tentativa = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
        hash_value = hashlib.sha1(tentativa.encode()).hexdigest()
        if hash_value.startswith("0" * (challenge_value // 2)):
            return tentativa


def main():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = miner_pb2_grpc.MineradorStub(channel)

        # Pega o ID da transação
        transaction_id = stub.GetTransactionID(miner_pb2.Empty()).id
        print(f"🆔 Transação atual: {transaction_id}")

        # Pega o desafio
        challenge = stub.GetChallenge(miner_pb2.TransactionID(id=transaction_id)).challengeValue
        print(f"🎯 Valor do desafio: {challenge}")

        # Faz a mineração
        solution = minerar(challenge)
        print(f"✅ Solução encontrada: {solution}")

        # Envia a solução
        client_id = random.randint(1, 999)
        response = stub.SubmitChallenge(miner_pb2.SubmitRequest(
            transactionID=transaction_id,
            clientID=client_id,
            solution=solution
        ))

        if response.result == 1:
            print("🏆 Desafio vencido!")
        elif response.result == 0:
            print("❌ Solução incorreta.")
        elif response.result == 2:
            print("⚠️ Já existe um vencedor para essa transação.")
        else:
            print("Erro na submissão.")

        # Consulta o vencedor
        winner = stub.GetWinner(miner_pb2.TransactionID(id=transaction_id)).clientID
        print(f"👑 Vencedor: {winner}")

        # Consulta a solução final
        solution_data = stub.GetSolution(miner_pb2.TransactionID(id=transaction_id))
        print(f"📄 Dados da transação: {solution_data}")


if __name__ == "__main__":
    main()
