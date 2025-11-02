# ⚙️ Relatório Técnico — Minerador RPC com gRPC em Python

## 🧩 Introdução

O projeto **Minerador RPC com gRPC em Python** tem como objetivo demonstrar a comunicação entre cliente e servidor utilizando **chamadas de procedimento remoto (RPC)**. O sistema simula um ambiente de mineração, no qual múltiplos clientes competem para resolver desafios matemáticos enviados pelo servidor, representando o processo de mineração distribuída.

---

## 🧠 Metodologia de Implementação

A implementação foi estruturada com base na arquitetura **cliente-servidor**, utilizando a tecnologia **gRPC (Google Remote Procedure Call)** para permitir a troca eficiente de mensagens binárias entre as partes envolvidas.

1. **Definição da Interface (.proto):**  
   O primeiro passo foi definir as mensagens e serviços no arquivo `.proto`. Esse arquivo estabelece quais funções o servidor oferece e quais tipos de dados são trocados.

2. **Geração dos Stubs:**  
   A partir do arquivo `.proto`, foram gerados os códigos-fonte auxiliares (stubs) tanto para o cliente quanto para o servidor, permitindo a comunicação via gRPC.

3. **Implementação do Servidor:**  
   O servidor foi desenvolvido para:
   - Criar e gerenciar transações de mineração;
   - Gerar desafios aleatórios para cada nova transação;
   - Validar soluções enviadas pelos clientes;
   - Registrar o vencedor da rodada e iniciar automaticamente uma nova.

4. **Implementação do Cliente:**  
   O cliente permite que o usuário:
   - Consulte informações sobre a transação atual;
   - Solicite o desafio em andamento;
   - Execute o processo de mineração localmente (buscando a solução correta);
   - Envie a solução ao servidor para validação.

5. **Comunicação e Sincronização:**  
   Cada cliente se conecta ao servidor e realiza chamadas remotas conforme as opções selecionadas no menu. Quando uma solução é encontrada, o servidor interrompe o desafio e declara o vencedor, mantendo o controle de transações sequenciais.

---

## 🧪 Testes Realizados

Os testes foram conduzidos em ambiente local, utilizando **Python 3.11** e **Windows 10**, com os seguintes componentes instalados:

- `grpcio`  
- `grpcio-tools`  
- `protobuf`

O ambiente foi configurado com múltiplos terminais, simulando um **servidor ativo** e **vários clientes concorrentes**.

### Procedimentos de Teste

1. Iniciou-se o servidor, que gerou automaticamente a primeira transação e o desafio correspondente.  
2. Em terminais separados, dois clientes foram executados simultaneamente, cada um com seu identificador único.  
3. Ambos os clientes iniciaram o processo de mineração.  
4. O servidor reconheceu a primeira solução válida recebida e declarou o vencedor.  
5. O ciclo se repetiu com a criação de novas transações.

---

## 📊 Resultados Obtidos

Durante os testes, observou-se:

- A comunicação entre cliente e servidor ocorreu de forma **estável e síncrona**, sem perda de mensagens.
- O servidor **gerenciou corretamente** o estado das transações e o registro dos vencedores.
- O uso do gRPC demonstrou **alta eficiência** na troca de dados, mesmo em execuções simultâneas.
- A mineração paralela, utilizando múltiplas threads por cliente, aumentou a chance de descoberta da solução e simulou o comportamento competitivo típico de sistemas distribuídos.

Exemplo de comportamento observado:
- O servidor cria uma transação e envia um desafio.  
- Dois clientes iniciam o processo de mineração.  
- Um deles encontra a solução primeiro, é declarado vencedor, e o servidor automaticamente inicia a próxima rodada.

---

## 🧩 Conclusão

O projeto demonstrou, de forma prática, o funcionamento de um sistema distribuído baseado em **chamadas de procedimento remoto (RPC)** utilizando gRPC.  
A implementação evidenciou:
- A importância da definição clara de interfaces (.proto);
- A eficiência do gRPC em comunicações cliente-servidor;
- A capacidade de simular ambientes de competição e sincronização em rede.

O sistema atendeu aos objetivos propostos, apresentando resultados consistentes e confirmando a viabilidade da comunicação distribuída com gRPC em Python.

---

## 🚀 Execução do Projeto

### Estrutura dos Arquivos
grpcCalc.proto
grpcCalc_server.py
grpcCalc_client.py
requirements.txt

markdown
Copiar código

### Passos para Execução
1. Instalar dependências:
   ```bash
   pip install -r requirements.txt
Gerar os stubs gRPC:

bash
Copiar código
python -m grpc_tools.protoc --proto_path=. --python_out=. --grpc_python_out=. grpcCalc.proto
Iniciar o servidor:

bash
Copiar código
python grpcCalc_server.py
Executar o cliente (em outro terminal):

bash
Copiar código
python grpcCalc_client.py localhost:50051 1
Abrir outros clientes para simular competição (mudando o ID).

🧾 Observações Finais
O projeto foi desenvolvido com foco educacional, destacando conceitos de RPC, concorrência e sincronização.

Não foram utilizados frameworks externos além dos necessários para o gRPC.

O relatório não contém trechos explícitos de código, apenas explicações conceituais e metodológicas.

Autor: Arthur Gothe
Disciplina: Programação Paralela e Distribuída
Ano: 2025