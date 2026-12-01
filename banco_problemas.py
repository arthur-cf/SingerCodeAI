def criar_banco_problemas():
    problemas = [
        {
            "id": 1,
            "codigo": "P01",
            "titulo": "Classificador de Triangulos",
            "tema": "Condicionais",
            "nivel": "Facil",
            "enunciado": (
                "Receba tres lados a, b e c. Verifique se eles formam um triangulo valido "
                "e classifique em Equilatero, Isosceles ou Escaleno."
            ),
            "fluxo": ("Entrada: a, b, c", "Validar lados", "Comparar igualdades", "Saida: tipo"),
            "etapas": (
                "Ler os tres valores numericos a, b e c usando float(input()).",
                "Verificar se a < b + c e b < a + c e c < a + b.",
                "Testar se os tres lados sao iguais (Equilatero).",
                "Testar se apenas dois sao iguais (Isosceles) ou todos diferentes (Escaleno)."
            ),
            "perguntas": [
                "O que precisa ser verdadeiro antes mesmo de classificar o tipo do triangulo?",
                "Se a=1, b=2 e c=10, esses segmentos conseguem fechar um triangulo?",
                "Por que o teste do Equilatero deve vir antes do Isosceles?"
            ],
            "casos_teste": [
                ("Lados negativos ou zero (0, 4, 5)", "Aceitar medidas impossiveis", "Garantir lados > 0"),
                ("Soma igual ao terceiro (2, 3, 5)", "Usar <= em vez de < na regra", "Nao forma triangulo")
            ]
        },
        {
            "id": 2,
            "codigo": "P02",
            "titulo": "Detector de Numeros Primos",
            "tema": "Lacos",
            "nivel": "Medio",
            "enunciado": "Dado um numero inteiro N, determine se ele e primo.",
            "fluxo": ("Entrada: inteiro N", "Testar N > 1", "Testar divisores", "Saida: resultado"),
            "etapas": (
                "Ler o numero inteiro N.",
                "Tratar os casos menores ou iguais a 1 (nao sao primos).",
                "Criar um laco for de 2 ate N - 1 testando se N % i == 0.",
                "Usar uma variavel booleana para registrar se achou divisor."
            ),
            "perguntas": [
                "O numero 1 e considerado primo?",
                "Qual e o unico numero par que tambem e primo?",
                "Se voce ja encontrou um divisor entre 2 e N-1, precisa continuar o laco?"
            ],
            "casos_teste": [
                ("N = 1 ou N = 0", "Classificar 1 como primo", "Tratar if n <= 1"),
                ("N = 2", "Laco falhar no 2", "Retornar que 2 e primo")
            ]
        },
        {
            "id": 3,
            "codigo": "P03",
            "titulo": "Sequencia de Fibonacci",
            "tema": "Lacos",
            "nivel": "Facil",
            "enunciado": "Calcule e exiba os N primeiros termos da sequencia de Fibonacci usando laco.",
            "fluxo": ("Entrada: N", "a=0, b=1", "proximo=a+b", "Saida: sequencia"),
            "etapas": (
                "Ler quantos termos N o usuario deseja gerar.",
                "Definir os dois termos iniciais: anterior = 0 e atual = 1.",
                "Usar um laco for para imprimir o termo e calcular proximo = anterior + atual.",
                "Atualizar as variaveis: anterior recebe atual, atual recebe proximo."
            ),
            "perguntas": [
                "Se voce atualizar 'anterior' antes de somar, o que acontece com o valor antigo?",
                "Como o codigo se comporta se o usuario pedir N = 1?"
            ],
            "casos_teste": [
                ("N = 0 ou negativo", "Imprimir termos mesmo com N=0", "Validar if n <= 0"),
                ("N = 1", "Imprimir dois termos quando pediu um", "Controlar quantidade no range")
            ]
        },
        {
            "id": 4,
            "codigo": "P04",
            "titulo": "Remover Duplicatas de Lista",
            "tema": "Listas",
            "nivel": "Medio",
            "enunciado": "Receba uma lista de numeros e gere uma nova lista sem repetidos mantendo a ordem.",
            "fluxo": ("Entrada: lista", "Criar lista limpa []", "Checar 'not in'", "Saida: sem repetidos"),
            "etapas": (
                "Definir ou ler a lista original.",
                "Criar uma lista vazia chamada resultado = [].",
                "Percorrer cada item da lista original com um for.",
                "Se o item ainda nao estiver em resultado, usar .append()."
            ),
            "perguntas": [
                "Por que usar set() direto pode alterar a ordem original?",
                "Qual operador verifica se um valor ja existe dentro de uma lista?"
            ],
            "casos_teste": [
                ("Lista vazia []", "Erro de indice ao tentar ler lista[0]", "Devolver [] sem erro"),
                ("Todos itens iguais [7, 7, 7]", "Apagar ou duplicar item", "Devolver [7]")
            ]
        },
        {
            "id": 5,
            "codigo": "P05",
            "titulo": "Busca Binaria em Lista Ordenada",
            "tema": "Listas",
            "nivel": "Medio",
            "enunciado": "Implemente a busca binaria em uma lista ordenada retornando o indice ou -1.",
            "fluxo": ("Entrada: lista e alvo", "Definir inicio e fim", "Dividir ao meio", "Saida: indice ou -1"),
            "etapas": (
                "Definir inicio = 0 e fim = len(lista) - 1.",
                "Construir o laco while inicio <= fim.",
                "Calcular meio = (inicio + fim) // 2 e comparar lista[meio] com o alvo.",
                "Ajustar inicio = meio + 1 ou fim = meio - 1."
            ),
            "perguntas": [
                "Qual deve ser a condicao do while: inicio < fim ou inicio <= fim?",
                "Por que dividimos o espaco de busca pela metade a cada passo?"
            ],
            "casos_teste": [
                ("Lista vazia []", "Tentar acessar lista[0]", "While nao inicia e retorna -1"),
                ("Alvo nas pontas", "Usar < em vez de <= e perder a ponta", "Testar primeiro e ultimo")
            ]
        },
        {
            "id": 6,
            "codigo": "P06",
            "titulo": "Ordenacao Bubble Sort",
            "tema": "Listas",
            "nivel": "Medio",
            "enunciado": "Ordene uma lista numerica em ordem crescente comparando pares vizinhos sem usar .sort().",
            "fluxo": ("Entrada: lista", "Laco externo", "Trocar se a > b", "Saida: ordenada"),
            "etapas": (
                "Guardar o tamanho da lista em n = len(lista).",
                "Criar laco externo para controlar as passagens pela lista.",
                "Criar laco interno de 0 ate n - 1 - i comparando lista[j] com lista[j + 1].",
                "Se lista[j] > lista[j + 1], trocar os dois elementos de posicao."
            ),
            "perguntas": [
                "Se j for ate o ultimo indice, o que acontece ao ler lista[j + 1]?",
                "Como parar o algoritmo mais cedo se nenhuma troca acontecer?"
            ],
            "casos_teste": [
                ("Lista com 1 elemento [42]", "IndexError no j + 1", "Garantir range correto"),
                ("Lista ja ordenada [1, 2, 3]", "Fazer todas passagens a toa", "Usar flag trocou")
            ]
        },
        {
            "id": 7,
            "codigo": "P07",
            "titulo": "Transposicao de Matriz",
            "tema": "Matrizes",
            "nivel": "Dificil",
            "enunciado": "Dada uma matriz, construa sua transposta onde as linhas viram colunas.",
            "fluxo": ("Entrada: matriz LxC", "Criar matriz CxL", "Trocar [i][j]", "Saida: transposta"),
            "etapas": (
                "Descobrir linhas = len(matriz) e colunas = len(matriz[0]).",
                "Criar a nova matriz transposta vazia.",
                "Usar dois lacos for para percorrer coluna j e linha i.",
                "Preencher cada nova linha com matriz[i][j]."
            ),
            "perguntas": [
                "Se a matriz original tem 2 linhas e 3 colunas, qual o tamanho da transposta?",
                "Qual indice varia mais rapido na montagem da transposta?"
            ],
            "casos_teste": [
                ("Matriz vazia []", "IndexError ao ler matriz[0]", "Verificar if len(matriz) == 0"),
                ("Matriz 1x1 [[9]]", "Assumir tamanho minimo 2x2", "Funcionar para 1x1")
            ]
        },
        {
            "id": 8,
            "codigo": "P08",
            "titulo": "Verificador de Palindromos",
            "tema": "Strings",
            "nivel": "Medio",
            "enunciado": "Verifique se uma frase e um palindromo ignorando espacos e maiusculas.",
            "fluxo": ("Entrada: texto", "Limpar texto", "Inverter texto", "Saida: True ou False"),
            "etapas": (
                "Converter o texto para minusculas com .lower().",
                "Remover espacos usando .replace(' ', '') ou um laco.",
                "Comparar a string limpa com texto_limpo[::-1].",
                "Exibir se e ou nao palindromo."
            ),
            "perguntas": [
                "Por que 'Arara' falharia sem o .lower()?",
                "Como comparar a primeira letra com a ultima usando um laco?"
            ],
            "casos_teste": [
                ("Frase com espacos", "Espacos quebram a comparacao", "Limpar espacos antes"),
                ("String vazia ''", "Comportamento indefinido", "Tratar entrada vazia antes")
            ]
        },
        {
            "id": 9,
            "codigo": "P09",
            "titulo": "Media de Notas com Validacao",
            "tema": "Funcoes",
            "nivel": "Facil",
            "enunciado": "Leia notas entre 0 e 10 ate digitar -1 e calcule a media das notas validas.",
            "fluxo": ("Entrada: notas ate -1", "Validar 0 <= n <= 10", "Acumular soma", "Saida: media"),
            "etapas": (
                "Inicializar soma = 0.0 e quantidade = 0.",
                "Criar laco while True para ler notas ate -1.",
                "Ignorar notas fora do intervalo [0, 10].",
                "Checar se quantidade > 0 antes de dividir soma / quantidade."
            ),
            "perguntas": [
                "O valor de parada -1 deve entrar na soma da media?",
                "O que acontece se o usuario digitar -1 logo no inicio?"
            ],
            "casos_teste": [
                ("Digitar -1 logo no inicio", "ZeroDivisionError ao dividir", "Checar if quantidade > 0"),
                ("Nota 15 ou -5", "Entrar nota invalida na conta", "Filtrar 0 <= nota <= 10")
            ]
        },
        {
            "id": 10,
            "codigo": "P10",
            "titulo": "Validador de Parenteses Balanceados",
            "tema": "Listas",
            "nivel": "Dificil",
            "enunciado": "Verifique se uma expressao tem parenteses () e colchetes [] balanceados usando lista.",
            "fluxo": ("Entrada: expressao", "Empilhar aberturas", "Desempilhar fechamentos", "Saida: valida ou erro"),
            "etapas": (
                "Criar uma lista vazia chamada pilha = [].",
                "Percorrer cada caractere da expressao.",
                "Se for '(' ou '[', adicionar na pilha com .append().",
                "Se for ')' ou ']', checar se a pilha nao esta vazia e se o topo combina."
            ),
            "perguntas": [
                "Por que apenas contar '(' e ')' nao funciona para ')(' ?",
                "Qual item da lista deve sair primeiro quando aparece um ')'?"
            ],
            "casos_teste": [
                ("Expressao ')('", "Dar .pop() em lista vazia", "Checar len(pilha) == 0 antes"),
                ("Sobra de abertura '((2+1)'", "Nao conferir se pilha ficou vazia", "Validar len(pilha) == 0 no fim")
            ]
        },
        {
            "id": 11,
            "codigo": "P11",
            "titulo": "Fatorial Recursivo",
            "tema": "Recursividade",
            "nivel": "Medio",
            "enunciado": "Implemente uma funcao recursiva para calcular o fatorial de um numero N >= 0.",
            "fluxo": ("Entrada: N", "Caso base N <= 1", "N * fat(N-1)", "Saida: resultado"),
            "etapas": (
                "Definir a funcao def fatorial(n):.",
                "Escrever o caso base: se n == 0 ou n == 1, retornar 1.",
                "Escrever a chamada recursiva: retornar n * fatorial(n - 1).",
                "Garantir que o usuario nao informe n negativo."
            ),
            "perguntas": [
                "O que acontece se voce esquecer o caso base na recursividade?",
                "Por que o argumento da chamada precisa diminuir (n - 1)?"
            ],
            "casos_teste": [
                ("N = 0", "Retornar 0 em vez de 1", "Incluir n == 0 no caso base"),
                ("N negativo (-3)", "RecursionError infinito", "Validar if n < 0 antes")
            ]
        },
        {
            "id": 12,
            "codigo": "P12",
            "titulo": "Contador de Frequencia de Palavras",
            "tema": "Dicionarios",
            "nivel": "Facil",
            "enunciado": "Receba uma frase e conte quantas vezes cada palavra aparece usando um dicionario.",
            "fluxo": ("Entrada: frase", "Quebrar .split()", "Atualizar dicionario", "Saida: contagens"),
            "etapas": (
                "Ler a frase, converter com .lower() e quebrar em palavras com .split().",
                "Criar um dicionario vazio: contagem = {}.",
                "Para cada palavra, checar se ela ja e uma chave do dicionario.",
                "Se existir, somar +1; se nao existir, criar contagem[palavra] = 1."
            ),
            "perguntas": [
                "Por que um dicionario e melhor que duas listas separadas aqui?",
                "O que acontece se fizer contagem[palavra] += 1 sem criar a chave antes?"
            ],
            "casos_teste": [
                ("Frase com pontuacao ('oi, oi!')", "Contar 'oi,' e 'oi!' separados", "Limpar pontuacoes antes"),
                ("Frase vazia ''", "Erro na leitura", "Retornar dicionario vazio {}")
            ]
        }
    ]
    return problemas


def buscar_problema_por_id(lista_problemas, id_procurado, indice=0):
    if indice >= len(lista_problemas):
        return None
    if lista_problemas[indice]["id"] == id_procurado:
        return lista_problemas[indice]
    return buscar_problema_por_id(lista_problemas, id_procurado, indice + 1)


def filtrar_problemas(lista_problemas, tema, indice=0, acumulador=None):
    if acumulador is None:
        acumulador = []
    if indice >= len(lista_problemas):
        return acumulador
    problema_atual = lista_problemas[indice]
    if tema.lower() in problema_atual["tema"].lower():
        acumulador.append(problema_atual)
    return filtrar_problemas(lista_problemas, tema, indice + 1, acumulador)
