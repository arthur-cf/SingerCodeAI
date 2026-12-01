import random


def somar_recursivo(numeros, indice=0):
    if indice >= len(numeros):
        return 0.0
    return numeros[indice] + somar_recursivo(numeros, indice + 1)


def calcular_media(numeros):
    if len(numeros) == 0:
        return 0.0
    return somar_recursivo(numeros) / len(numeros)


def simular_comparacao(lista_problemas):
    resultados = {
        "uso_direto": [],
        "com_singercode": []
    }

    for problema in lista_problemas:
        resultados["uso_direto"].append({
            "codigo": problema["codigo"],
            "tempo_seg": round(random.uniform(90.0, 175.0), 1),
            "casos_borda_pct": round(random.uniform(22.0, 48.0), 1),
            "autonomia": round(random.uniform(2.0, 4.5), 1),
            "dificuldade_percebida": round(random.uniform(48.0, 68.0), 1)
        })

        resultados["com_singercode"].append({
            "codigo": problema["codigo"],
            "tempo_seg": round(random.uniform(140.0, 240.0), 1),
            "casos_borda_pct": round(random.uniform(78.0, 96.0), 1),
            "autonomia": round(random.uniform(7.8, 9.6), 1),
            "dificuldade_percebida": round(random.uniform(24.0, 42.0), 1)
        })

    return resultados


def extrair_valores(lista_itens, chave):
    valores = []
    for item in lista_itens:
        valores.append(item[chave])
    return valores


def resumir_resultados(resultados):
    grupo_a = resultados["uso_direto"]
    grupo_b = resultados["com_singercode"]
    metricas = ("tempo_seg", "casos_borda_pct", "autonomia", "dificuldade_percebida")
    resumo = {}

    for metrica in metricas:
        lista_a = extrair_valores(grupo_a, metrica)
        lista_b = extrair_valores(grupo_b, metrica)
        resumo[metrica] = (round(calcular_media(lista_a), 2), round(calcular_media(lista_b), 2))

    return resumo


def desenhar_barra(valor, maximo, largura=25):
    if maximo <= 0:
        proporcao = 0
    else:
        proporcao = valor / maximo
    if proporcao > 1:
        proporcao = 1
    preenchido = int(proporcao * largura)
    vazio = largura - preenchido
    return "[" + ("#" * preenchido) + ("-" * vazio) + "]"


def exibir_comparacao(resultados):
    resumo = resumir_resultados(resultados)

    print("\n" + "=" * 68)
    print(" COMPARACAO: COPIAR CODIGO PRONTO vs USAR O SINGERCODE")
    print("=" * 68)

    descricoes = [
        ("casos_borda_pct", "Erros de borda encontrados", 100.0, "%"),
        ("autonomia", "Autonomia para resolver sozinho (0 a 10)", 10.0, "/10"),
        ("dificuldade_percebida", "Cansaco / sobrecarga mental (menor e melhor)", 100.0, " pts"),
        ("tempo_seg", "Tempo medio por exercicio", 300.0, "s")
    ]

    for chave, rotulo, maximo, unidade in descricoes:
        media_a, media_b = resumo[chave]
        barra_a = desenhar_barra(media_a, maximo)
        barra_b = desenhar_barra(media_b, maximo)

        print(f"\n {rotulo}:")
        print(f"  Resposta direta : {barra_a} {media_a}{unidade}")
        print(f"  Com SingerCode  : {barra_b} {media_b}{unidade}")

    print("=" * 68)
