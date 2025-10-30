# 🧠 Relatório Técnico — Minerador RPC com gRPC em Python

## 🎯 Objetivo
O projeto teve como objetivo implementar um sistema cliente-servidor utilizando chamadas de procedimento remoto (**RPC**) com **gRPC** em Python. A proposta foi simular um processo de mineração, onde o cliente envia um desafio e o servidor tenta encontrar uma solução que satisfaça uma condição de hash.

---

## 🧠 Metodologia de Implementação
O desenvolvimento foi dividido em quatro etapas principais:

1. **Definição do serviço RPC**  
   Foi criado o arquivo `miner.proto`, que define as mensagens trocadas entre cliente e servidor e o serviço `MineradorService`, contendo o método remoto `Minerar`.

2. **Geração do código gRPC**  
   Utilizou-se o comando `grpc_tools.protoc` para gerar automaticamente os arquivos Python (`miner_pb2.py` e `miner_pb2_grpc.py`) responsáveis pela comunicação entre cliente e servidor.

3. **Implementação do Servidor (`server.py`)**  
   O servidor foi programado para receber desafios e processar a mineração. Ele gera tentativas aleatórias e calcula seus hashes até encontrar uma que comece com uma quantidade de zeros proporcional ao valor do desafio.

4. **Implementação do Cliente (`client.py`)**  
   O cliente conecta-se ao servidor via gRPC, envia o valor do desafio e recebe a solução encontrada. Ele também exibe informações sobre a transação, vencedor e dados retornados.

---

## 🧩 Estrutura do Projeto
minerador_grpc/
├── miner.proto
├── miner_pb2.py
├── miner_pb2_grpc.py
├── server.py
├── client.py
├── requirements.txt
├── README.md
└── .gitignore

yaml
Copiar código

---

## ⚙️ Tecnologias Utilizadas
| Tecnologia | Finalidade |
|-------------|-------------|
| **Python 3.11+** | Linguagem de programação |
| **gRPC** | Comunicação RPC |
| **Protocol Buffers** | Estruturação e serialização de mensagens |
| **hashlib** | Geração de hash SHA-1 |
| **random / string** | Criação de tentativas aleatórias |
| **venv** | Isolamento do ambiente virtual |

---
# 🧪 Testes e Resultados

## 💻 Ambiente de Teste

Os testes foram realizados em um ambiente local com:

- Python 3.11
- Sistema operacional Windows 10
- Execução do servidor e do cliente em terminais separados

## 📊 Resultados Obtidos

Durante os testes, o sistema foi executado diversas vezes, com o servidor criando novas transações e o cliente resolvendo os desafios.

**Exemplo de Saída:**

🆔 Transação atual: 3
🎯 Valor do desafio: 9
⛏️ Minerando... Desafio: 9
✅ Solução encontrada: O83XfF4HGB
🏆 Desafio vencido!
👑 Vencedor: 389
📄 Dados da transação: transactionID: 3
solution: "O83XfF4HGB"
challenge: 9

markdown
Copiar código

### Interpretação dos Resultados

- **Transação atual:** identifica qual desafio está sendo resolvido.  
- **Valor do desafio:** define a dificuldade. Quanto maior o valor, mais zeros iniciais a hash deve ter, tornando o processo mais demorado.  
- **Solução encontrada:** string que, ao ser convertida em hash, cumpre o critério do desafio.  
- **Vencedor:** ID aleatório que representa o cliente que resolveu o desafio.  
- **Dados da transação:** confirmam que a solução foi validada e armazenada pelo servidor.  

Nos testes realizados, a mineração foi instantânea para desafios baixos (até 10).  
Ao aumentar o valor do desafio manualmente (ex.: 15, 20, 25), observou-se um aumento no tempo de processamento — simulando o comportamento real de mineração, onde a dificuldade influencia diretamente o tempo necessário para encontrar uma solução válida.

## 📈 Análise dos Resultados

O projeto demonstrou com sucesso o princípio fundamental do RPC, onde o cliente executa procedimentos remotos no servidor de forma transparente.  
Os resultados mostraram que:

- A comunicação entre cliente e servidor é confiável e estável.  
- A sincronização de dados é consistente — o cliente recebe respostas corretas e o servidor mantém o histórico de transações.  
- O tempo de execução cresce de forma quase exponencial conforme o desafio aumenta, refletindo o comportamento típico de algoritmos de mineração baseados em hash.  

A experiência prática confirmou a importância da definição clara dos contratos de comunicação (`.proto`) e mostrou como o gRPC facilita a implementação de sistemas distribuídos.


## 🧩 Considerações Finais
O projeto demonstrou com sucesso o funcionamento do **RPC** usando **gRPC** em Python.  
A comunicação entre cliente e servidor foi implementada de maneira eficiente, e o sistema simulou corretamente o processo de mineração.  
O trabalho permitiu compreender conceitos de computação distribuída, serialização de dados e execução remota de procedimentos.  

O código é modular, extensível e pode ser adaptado para novos experimentos envolvendo escalabilidade, múltiplos clientes e variação de dificuldade.

---

## 🧑‍🏫 Disciplina
**Programação Paralela e Distribuída (PPD)**  
Professor: **Breno Krohling**  
Instituição: **MULTIVIX**

---