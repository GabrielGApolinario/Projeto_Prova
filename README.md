# Projeto Prova

## Desafio 1 – Votação
Sistema que registra votos para Ana, Bruno e Carlos e informa o vencedor ou empate.

- Estruturas: lista, count(), condicionais

Exemplo:
Entrada:
Ana
Bruno
Ana
fim

Saída:
Ana: 2 votos
Bruno: 1 votos
Carlos: 0 votos
Vencedor: Ana


## Desafio 2 – Editor com Pilha
Simula um editor com função desfazer (LIFO).

- Estruturas: pilha (lista), append(), pop()

Exemplo:
Digite: casa
Digite: azul
Desfazer

Resultado:
Texto atual: casa


## Desafio 3 – Fila de Atendimento
Simula atendimento por ordem de chegada (FIFO).

- Estruturas: fila (lista), append(), pop(0)

Exemplo:
Entrada:
Ana, João, Maria

Saída:
Atendendo: Ana
Fila: João -> Maria


## Como executar
Selecione o arquivo e execute o código desejado.
python desafio_01_SistemadeVotacao.py
python desafio_02_EditorcomDesfazer.py
python desafio_03_FiladeAtendimento.py

## Editor com Desfazer:
Opções:
1 - Digitar palavra (Adicione uma palavra[olá])
2 - Desfazer (Remove a ultima palavra adicionada)
3 - Mostrar texto (Mostra o texto atual)
4 - Sair (Termina o programa)

Ao executar o programa, digite o número correspondendo a opção que deseja(1-4)

## Sistema de Votação:
Opção:
Digite o candidato (Ana, Bruno, Carlos) ou 'fim' para encerrar:

Ao executar o programa, digite um dos canditos(Ana, Bruno, Carlos).
Repita quanta vezes quiser.
Quando estiver satisfeito, digite "fim".
No final irá aparecer os votos no terminal de cada candidato.

## Fila de Atendimento:
Opções:
1 - Adicionar aluno (Adiciona o aluno na fila(João))
2 - Atender aluno (Atende o primeiro aluno adicionado da fila)
Exemplo:
Fila: Ana, João
Ao atender → Ana será removida da fila
3 - Mostrar fila (Mostra a fila atual)
4 - Sair (Termina o programa)

Ao executar o programa, digite o número correspondendo a opção que deseja(1-4)
