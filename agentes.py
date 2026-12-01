FRASES_BLOQUEADAS = (
    "me de o codigo pronto",
    "codigo completo",
    "resolva pra mim",
    "faz pra mim",
    "faca pra mim",
    "resposta pronta",
    "so me da o codigo",
    "escreva tudo",
)


def verificar_pedido_pronto(texto):
    texto_limpo = texto.lower().strip()
    for frase in FRASES_BLOQUEADAS:
        if frase in texto_limpo:
            aviso = (
                "[AVISO] Aqui nao entregamos o codigo pronto ('" + frase + "').\n"
                "A ideia e voce construir a logica passo a passo com a Judite e os agentes."
            )
            return (True, aviso)
    return (False, "")


def normalizar_texto(texto):
    mapa = {
        "á": "a", "à": "a", "ã": "a", "â": "a",
        "é": "e", "ê": "e", "í": "i",
        "ó": "o", "ô": "o", "õ": "o",
        "ú": "u", "ç": "c"
    }
    resultado = ""
    for ch in texto.lower():
        if ch in mapa:
            resultado += mapa[ch]
        else:
            resultado += ch
    return resultado


def extrair_secoes(linhas, indice=0, secao_atual="enunciado", dados=None):
    if dados is None:
        dados = {
            "campos_entrada": [],
            "requisitos_numerados": [],
            "regras": [],
            "exemplo_entrada": [],
            "exemplo_saida": []
        }

    if indice >= len(linhas):
        return dados

    linha = linhas[indice].strip()
    linha_norm = normalizar_texto(linha)

    if linha_norm.startswith("exemplo de entrada"):
        secao_atual = "entrada"
    elif linha_norm.startswith("exemplo de saida"):
        secao_atual = "saida"
    elif linha_norm == "regras" or linha_norm.startswith("regras:"):
        secao_atual = "regras"
    elif linha_norm == "enunciado" or linha_norm.startswith("enunciado:"):
        secao_atual = "enunciado"
    elif linha != "":
        if secao_atual == "entrada":
            dados["exemplo_entrada"].append(linha)
        elif secao_atual == "saida":
            dados["exemplo_saida"].append(linha)
        elif secao_atual == "regras":
            dados["regras"].append(linha.lstrip("- ").strip())
        else:
            partes = linha.split(".", 1)
            if len(partes) == 2 and partes[0].strip().isdigit():
                dados["requisitos_numerados"].append(partes[1].strip())
            elif linha.startswith("- "):
                dados["campos_entrada"].append(linha[2:].strip())

    return extrair_secoes(linhas, indice + 1, secao_atual, dados)


def classificar_enunciado(enunciado):
    texto = normalizar_texto(enunciado)

    if "dicionario" in texto and "lista" in texto:
        return "Listas e Dicionarios"

    mapa_temas = {
        "Matrizes": ("matriz", "bidimensional", "diagonal", "transposta"),
        "Recursividade": ("recursiv", "fatorial", "caso base"),
        "Dicionarios": ("dicionario", "chave", "frequencia", "ocorrencia"),
        "Listas": ("lista", "vetor", "ordena", "bubble", "duplicado", "indice", "maior", "menor"),
        "Strings": ("string", "frase", "palavra", "vogal", "palindromo", "letra"),
        "Lacos": ("ate que", "enquanto", "repet", "media", "primo", "fibonacci", "soma", "n linhas"),
    }

    pontos = {}
    for tema, palavras in mapa_temas.items():
        total = 0
        for palavra in palavras:
            if palavra in texto:
                total += 1
        pontos[tema] = total

    if "linha" in texto and "coluna" in texto:
        pontos["Matrizes"] += 2

    melhor_tema = "Logica Geral"
    maior_ponto = 0
    for tema, qtd in pontos.items():
        if qtd > maior_ponto:
            maior_ponto = qtd
            melhor_tema = tema

    return melhor_tema


def tem_leitura_n_linhas(texto_norm, secoes):
    if "proximas n linhas" in texto_norm or "n linhas" in texto_norm:
        return True
    if "quantidade de" in texto_norm and len(secoes["campos_entrada"]) >= 2:
        return True
    return False


def tem_varios_campos_por_linha(secoes):
    for linha in secoes["exemplo_entrada"]:
        if len(linha.split()) >= 2:
            return True
    return len(secoes["campos_entrada"]) >= 2


def judite_decompor(titulo, enunciado):
    tema = classificar_enunciado(enunciado)
    texto_norm = normalizar_texto(enunciado)
    secoes = extrair_secoes(enunciado.split("\n"))

    tem_n = tem_leitura_n_linhas(texto_norm, secoes)
    multiplos = tem_varios_campos_por_linha(secoes)
    usa_lista_dict = ("lista" in texto_norm and "dicionario" in texto_norm)

    if len(secoes["requisitos_numerados"]) >= 2 or usa_lista_dict or tem_n:
        etapas_lista = []

        if tem_n and multiplos:
            etapas_lista.append(
                "Ler o inteiro N primeiro e usar 'for i in range(N):' lendo cada linha com input().split() "
                "para separar os campos e converter numeros (int/float)."
            )
        elif tem_n:
            etapas_lista.append(
                "Ler a quantidade N com int(input()) e montar um laco 'for i in range(N):' para ler as entradas."
            )

        for req in secoes["requisitos_numerados"]:
            req_norm = normalizar_texto(req)
            dica_extra = ""
            if "em uma lista" in req_norm or ("guardar" in req_norm and "lista" in req_norm):
                dica_extra = " (crie lista = [] antes do laco e use lista.append(item))."
            elif "dicionario" in req_norm:
                dica_extra = " (monte um dict com chaves claras para os campos lidos)."
            elif "lista" in req_norm:
                dica_extra = " (crie lista = [] antes do laco e use lista.append(item))."
            elif "menos de" in req_norm or "maior que" in req_norm or "filtr" in req_norm:
                dica_extra = " (percorra a lista com 'for' e use um 'if' para filtrar)."
            elif "total" in req_norm or "soma" in req_norm:
                dica_extra = " (inicialize total = 0.0 e acumule item a item)."
            elif "maior" in req_norm or "menor" in req_norm:
                dica_extra = " (comece assumindo o primeiro item como referencia e compare no 'for')."
            etapas_lista.append(req + dica_extra)

        if "funcao" in texto_norm or "funcoes" in texto_norm:
            etapas_lista.append(
                "Organizar o codigo em funcoes pequenas (def): uma para ler os dados e "
                "outras para filtrar ou calcular."
            )

        if len(secoes["exemplo_saida"]) > 0:
            etapas_lista.append(
                "Conferir o formato exato da saida (titulos, unidades e casas decimais como :.2f) "
                "comparando com o exemplo."
            )

        fluxo = (
            "Entrada (" + ("N + linhas" if tem_n else "dados") + ")",
            "Estrutura (" + ("Lista de Dicts" if usa_lista_dict else tema) + ")",
            "Funcoes de Processamento",
            "Saida Formatada"
        )

        return {
            "agente": "Judite",
            "titulo": titulo,
            "tema": tema,
            "fluxo": fluxo,
            "etapas": tuple(etapas_lista),
            "dica_foco": "Faca apenas a Etapa 1 primeiro e teste com print() antes de ir para a proxima."
        }

    roteiros = {
        "Matrizes": (
            ("Entrada: ler linhas e colunas", "Criar matriz", "Dois lacos for", "Saida final"),
            (
                "Identificar quantas linhas e colunas a matriz possui (len(matriz) e len(matriz[0])).",
                "Criar o laco externo 'for i in range(linhas):' para percorrer as linhas.",
                "Criar o laco interno 'for j in range(colunas):' para acessar matriz[i][j].",
                "Aplicar a regra do enunciado em cada celula e exibir o resultado."
            )
        ),
        "Listas e Dicionarios": (
            ("Ler registros", "Guardar dict na lista", "Percorrer e filtrar", "Saida formatada"),
            (
                "Criar uma lista principal vazia antes do laco.",
                "A cada leitura, criar um dicionario para o item e adicionar na lista com .append().",
                "Criar funcoes separadas para percorrer a lista e fazer filtros, somas ou buscas.",
                "Imprimir os resultados exatamente no formato pedido."
            )
        ),
        "Listas": (
            ("Entrada: lista de dados", "Variavel de controle", "Percorrer itens", "Saida formatada"),
            (
                "Definir como os dados serao guardados na lista.",
                "Inicializar variaveis auxiliares antes do laco (ex: resultado = [] ou maior = lista[0]).",
                "Percorrer os itens com 'for item in lista:' ou 'range(len(lista))'.",
                "Testar a lista resultante imprimindo o resultado."
            )
        ),
        "Dicionarios": (
            ("Entrada de dados", "Criar dicionario {}", "Atualizar chaves", "Exibir pares"),
            (
                "Preparar os dados de entrada (ex: quebrar texto com .split()).",
                "Inicializar um dicionario vazio: registro = {}.",
                "Para cada item, checar 'if item in registro:' para atualizar ou criar a chave.",
                "Percorrer 'for chave in registro:' para mostrar os resultados."
            )
        ),
        "Recursividade": (
            ("Entrada: parametro N", "Checar Caso Base", "Chamada Menor (N-1)", "Retornar valor"),
            (
                "Definir a funcao com o parametro que varia a cada chamada.",
                "Escrever primeiro a condicao de parada onde a funcao para de se chamar.",
                "Escrever a chamada recursiva passando um problema menor.",
                "Testar primeiro com valores pequenos (ex: N=0, N=1, N=2)."
            )
        ),
        "Strings": (
            ("Entrada: texto bruto", "Padronizar (.lower)", "Percorrer letras", "Saida limpa"),
            (
                "Ler a frase ou palavra usando input().",
                "Padronizar o texto com .lower() e .strip().",
                "Percorrer caractere por caractere usando 'for letra in texto:'.",
                "Contar ou montar o resultado pedido."
            )
        ),
        "Lacos": (
            ("Entrada / Acumulador", "Condicao do while/for", "Atualizar valores", "Saida final"),
            (
                "Inicializar acumuladores e contadores antes do laco (ex: soma = 0, qtd = 0).",
                "Escolher entre 'while' (condicao de parada) ou 'for' (quantidade fixa).",
                "Garantir que dentro do laco a condicao de parada seja atualizada.",
                "Validar se precisa proteger contra divisao por zero antes do print()."
            )
        ),
        "Logica Geral": (
            ("Entrada (input)", "Validacao (if)", "Processamento", "Saida (print)"),
            (
                "Identificar quais dados entram no programa e seus tipos (int, float, str).",
                "Escrever as condicoes de validacao usando if / elif / else.",
                "Implementar o calculo ou transformacao passo a passo.",
                "Formatar o print() exatamente como pedido."
            )
        ),
    }

    fluxo, etapas = roteiros[tema]

    return {
        "agente": "Judite",
        "titulo": titulo,
        "tema": tema,
        "fluxo": fluxo,
        "etapas": etapas,
        "dica_foco": "Faca apenas a Etapa 1 primeiro e teste com print() antes de ir para a proxima."
    }


def exibir_etapas(etapas, indice=0, interativo=True):
    if indice >= len(etapas):
        return 0

    print(f"  [Etapa {indice + 1}/{len(etapas)}] {etapas[indice]}")
    if interativo and indice < len(etapas) - 1:
        input("  -> Aperte ENTER quando concluir esta etapa para ver a proxima...")

    return 1 + exibir_etapas(etapas, indice + 1, interativo)


def socratico_analisar(codigo, mensagem_erro, duvida, conceito="Geral"):
    perguntas = []
    sugestoes = []
    erro_lower = mensagem_erro.lower()
    cod_lower = codigo.lower()
    duvida_lower = duvida.lower()

    if "indexerror" in erro_lower:
        diagnostico = "Acesso a indice fora dos limites da lista ou string (IndexError)."
        perguntas.append("Em Python, qual e o primeiro indice de uma lista e qual e o ultimo?")
        perguntas.append("Voce usou range(len(lista) + 1) ou acessou lista[i + 1] na ultima volta?")
        sugestoes.append("Coloque um print(i) antes da linha do erro para ver ate onde o indice vai.")

    elif "zerodivisionerror" in erro_lower:
        diagnostico = "Tentativa de divisao por zero (ZeroDivisionError)."
        perguntas.append("Em que situacao o denominador da sua divisao pode valer 0?")
        perguntas.append("O que o programa deveria fazer se nenhum valor valido for inserido?")
        sugestoes.append("Adicione um 'if denominador != 0:' antes de dividir.")

    elif "typeerror" in erro_lower or "valueerror" in erro_lower:
        diagnostico = "Incompatibilidade de tipos de dados (TypeError/ValueError)."
        perguntas.append("Voce lembrou que input() sempre devolve texto (str)?")
        perguntas.append("Tentou somar texto com numero ou usar int() em uma letra?")
        sugestoes.append("Use print(type(variavel)) para descobrir o tipo real da variavel.")

    elif "recursionerror" in erro_lower:
        diagnostico = "Recursao infinita sem atingir a condicao de parada (RecursionError)."
        perguntas.append("Qual e a condicao onde a funcao para de chamar a si mesma?")
        perguntas.append("O parametro passado na chamada recursiva esta diminuindo?")
        sugestoes.append("Teste a funcao no papel para N = 0 e N = 1.")

    elif "keyerror" in erro_lower:
        diagnostico = "Tentativa de acessar uma chave que nao existe no dicionario (KeyError)."
        perguntas.append("Voce verificou com 'if chave in dicionario:' antes de ler ou somar?")
        sugestoes.append("Use dicionario.get(chave, 0) ou inicialize a chave com if/else.")

    elif "while" in cod_lower and "+=" not in cod_lower and "-=" not in cod_lower and "break" not in cod_lower:
        diagnostico = "Possivel laco infinito detectado no 'while'."
        perguntas.append("Qual variavel faz a condicao do while ficar falsa para o programa terminar?")
        perguntas.append("Essa variavel esta sendo atualizada dentro do bloco do while?")
        sugestoes.append("Faca um teste de mesa anotando os valores nas 3 primeiras voltas do laco.")

    elif "input(" in cod_lower and "int(" not in cod_lower and "float(" not in cod_lower and ("+" in cod_lower or "/" in cod_lower):
        diagnostico = "Uso de input() sem conversao numerica antes de contas."
        perguntas.append("O que acontece em Python quando somamos duas strings, como '5' + '3'?")
        sugestoes.append("Converta a entrada usando int(input(...)) ou float(input(...)) se for numero.")

    elif duvida_lower != "":
        diagnostico = f"Orientacao sobre {conceito}."
        perguntas.append("Se voce tivesse que resolver esse problema no papel para 3 valores, qual seria o passo 1?")
        perguntas.append("Quais variaveis voce precisa guardar na memoria enquanto o programa roda?")
        sugestoes.append("Escreva a ideia em comentarios (#) antes de escrever Python.")

    else:
        diagnostico = f"Revisao geral em {conceito}."
        perguntas.append("Todas as variaveis usadas dentro dos lacos foram criadas antes do laco comecar?")
        perguntas.append("O seu codigo funciona tanto para valores grandes quanto para casos vazios ou zero?")
        sugestoes.append("Teste manualmente com pelo menos 2 exemplos diferentes.")

    return {
        "agente": "Agente Socratico",
        "diagnostico": diagnostico,
        "perguntas": perguntas,
        "sugestoes": sugestoes
    }


def socratico_enunciado(enunciado):
    tema = classificar_enunciado(enunciado)
    texto_norm = normalizar_texto(enunciado)
    secoes = extrair_secoes(enunciado.split("\n"))
    perguntas = []
    sugestoes = []

    if tem_varios_campos_por_linha(secoes):
        perguntas.append(
            "Quando varios dados chegam na mesma linha separados por espaco, "
            "como o .split() ajuda a separar texto, inteiros e floats?"
        )
    else:
        perguntas.append("Qual e a entrada exata que o programa precisa ler do usuario?")

    if tema == "Listas e Dicionarios":
        perguntas.append(
            "Qual estrutura fica 'por fora' guardando todos os registros, "
            "e quais chaves voce vai usar no dicionario de cada item?"
        )
    elif tema == "Lacos":
        perguntas.append("O problema pede para repetir um numero conhecido de vezes (for) ou ate uma condicao acontecer (while)?")
    elif tema == "Listas":
        perguntas.append("Voce precisa guardar todos os valores numa lista para consultar depois, ou da para calcular na hora?")
    elif tema == "Dicionarios":
        perguntas.append("Qual informacao sera a 'chave' e qual sera o 'valor' guardado no dicionario?")
    elif tema == "Recursividade":
        perguntas.append("Qual e o caso mais simples possivel desse problema que voce consegue responder sem fazer conta?")
    elif tema == "Matrizes":
        perguntas.append("Como voce relaciona o indice da linha (i) com o indice da coluna (j) nessa questao?")
    else:
        perguntas.append("Quais condicoes (if/else) mudam o caminho do seu programa?")

    if "maior" in texto_norm or "menor" in texto_norm:
        perguntas.append(
            "Para achar o maior ou menor item da lista, com qual elemento voce deve inicializar "
            "a variavel de referencia antes de comecar o 'for'?"
        )

    if "valor total" in texto_norm or ("total" in texto_norm and "preco" in texto_norm):
        perguntas.append(
            "Na conta do valor total, voce precisa multiplicar a quantidade pelo preco unitario "
            "de cada item antes de somar no acumulador?"
        )

    if "funcao" in texto_norm or "funcoes" in texto_norm:
        perguntas.append(
            "Como voce pode dividir o programa em funcoes pequenas (por exemplo: uma para ler "
            "os dados e outra para processar) sem resolver tudo em um bloco unico?"
        )
        sugestoes.append("Escreva primeiro apenas a funcao de leitura e teste imprimindo a lista.")
    else:
        sugestoes.append("Comece respondendo a pergunta 1 e teste apenas a leitura da entrada com print().")

    return {
        "agente": "Agente Socratico",
        "diagnostico": f"Orientacao inicial para questao de {tema}.",
        "perguntas": perguntas,
        "sugestoes": sugestoes
    }


def contar_estruturas(linhas, indice=0, contagem=None):
    if contagem is None:
        contagem = {
            "total_linhas": 0,
            "funcoes_def": 0,
            "condicionais_if": 0,
            "lacos_for_while": 0,
            "entradas_input": 0
        }

    if indice >= len(linhas):
        return contagem

    linha = linhas[indice].strip()
    if linha != "" and not linha.startswith("#"):
        contagem["total_linhas"] += 1
        if linha.startswith("def "):
            contagem["funcoes_def"] += 1
        if linha.startswith("if ") or linha.startswith("elif "):
            contagem["condicionais_if"] += 1
        if linha.startswith("for ") or linha.startswith("while "):
            contagem["lacos_for_while"] += 1
        if "input(" in linha:
            contagem["entradas_input"] += 1

    return contar_estruturas(linhas, indice + 1, contagem)


def adversarial_auditar(codigo, enunciado=""):
    base = normalizar_texto(codigo + " " + enunciado)
    secoes = extrair_secoes(enunciado.split("\n"))
    casos = []

    if tem_varios_campos_por_linha(secoes):
        exemplo_linha = "dados separados por espaco"
        for lin in secoes["exemplo_entrada"]:
            if len(lin.split()) >= 2:
                exemplo_linha = lin
                break
        casos.append((
            f"Campos na mesma linha sem conversao de tipo (ex: '{exemplo_linha}')",
            "input().split() devolve tudo como texto (str); comparar ou multiplicar sem converter gera TypeError.",
            "Converta cada numero usando int() ou float() apos o .split()."
        ))

    if "lista" in base or "[" in base or "vetor" in base or "append" in base:
        casos.append((
            "Quantidade N = 0 (Lista Vazia [])",
            "Acessar lista[0] ao buscar o maior/menor elemento gera IndexError.",
            "Verifique 'if len(lista) == 0:' antes de buscar extremos ou calcular medias."
        ))

    if "maior" in base or "menor" in base:
        casos.append((
            "Empate entre dois itens com o mesmo maior/menor valor",
            "Dependendo se usa > ou >=, o programa escolhe o primeiro ou o ultimo empatado.",
            "Teste dois itens com valores iguais para conferir o comportamento."
        ))

    if "menos de" in base or "reposicao" in base or "maior que" in base or "abaixo de" in base:
        casos.append((
            "Nenhum item atende ao criterio do filtro",
            "O programa pode imprimir apenas o titulo vazio sem retorno claro.",
            "Teste uma entrada onde nenhum item entra na condicao do if."
        ))

    if ".00" in enunciado or "r$" in base:
        casos.append((
            "Formatacao numerica com 2 casas decimais (ex: 10.0 vs 10.00)",
            "Um print(total) comum omite o zero final.",
            "Use f'{total:.2f}' para garantir exatamente duas casas decimais."
        ))

    if "/" in base or "media" in base or "divis" in base:
        casos.append((
            "Denominador igual a Zero (0)",
            "Se nenhum dado valido for lido, ocorre ZeroDivisionError.",
            "Proteja a divisao com 'if quantidade > 0:'."
        ))

    if "while" in base or "ate que" in base:
        casos.append((
            "Condicao de parada logo na primeira entrada",
            "O usuario digita o valor de parada (ex: 0 ou -1) de primeira.",
            "Garanta que o laco encerra limpo sem acumular o valor de parada."
        ))

    if "recursiv" in base:
        casos.append((
            "Entrada negativa ou zero em funcao recursiva",
            "Pode causar RecursionError se a parada nao cobrir <= 0.",
            "Valide entradas negativas e teste o caso base isolado."
        ))

    if "{" in base or "dicionario" in base:
        casos.append((
            "Chave digitada errada ou inexistente no dicionario",
            "Ler dicionario['chave_errada'] causa KeyError imediato.",
            "Mantenha os nomes das chaves padronizados em todas as funcoes."
        ))

    if len(casos) == 0:
        casos.append((
            "Entrada de texto quando se esperava numero",
            "int('abc') interrompe o programa com ValueError.",
            "Valide entradas ou oriente o usuario com mensagens claras."
        ))
        casos.append((
            "Valores negativos, zero ou extremos",
            "Muitos codigos falham quando recebem 0 ou numeros negativos.",
            "Teste manualmente com 0, negativos e repeticoes."
        ))

    return {
        "agente": "Agente Adversarial",
        "casos_teste": casos
    }


def gerar_prompt_ajuda(enunciado, duvida):
    return (
        "\"Estou tentando resolver este exercicio em Python por conta propria:\n"
        f"Enunciado: {enunciado}\n"
        f"Minha duvida: {duvida}\n"
        "Nao me de o codigo pronto. Me faca apenas 2 perguntas para destravar meu raciocinio "
        "e aponte 2 casos de teste que eu preciso verificar.\""
    )
