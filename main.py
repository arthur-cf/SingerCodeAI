from banco_problemas import (
    criar_banco_problemas,
    buscar_problema_por_id,
    filtrar_problemas
)
from agentes import (
    verificar_pedido_pronto,
    judite_decompor,
    exibir_etapas,
    socratico_analisar,
    socratico_enunciado,
    contar_estruturas,
    adversarial_auditar,
    gerar_prompt_ajuda
)
from sessao import (
    criar_sessao,
    registrar_tentativa,
    exibir_painel_sessao
)
from comparativo import (
    simular_comparacao,
    exibir_comparacao
)


OPCOES_MENU = (
    (1, "Colar enunciado de exercicio (Judite + Agentes)"),
    (2, "Lista de exercicios para treinar"),
    (3, "Analisar meu codigo Python"),
    (4, "Comparar metodos (resposta direta vs SingerCode)"),
    (5, "Ver historico da sessao"),
    (0, "Sair")
)


def imprimir_cabecalho():
    print("\n" + "=" * 66)
    print("   SINGERCODE - ASSISTENTE DE LOGICA EM PYTHON")
    print("   Judite | Agente Socratico | Agente Adversarial")
    print("=" * 66)


def ler_inteiro(mensagem, minimo, maximo):
    entrada = input(mensagem).strip()
    try:
        valor = int(entrada)
        if minimo <= valor <= maximo:
            return valor
        print(f"  Digite um numero entre {minimo} e {maximo}.")
    except ValueError:
        print("  Entrada invalida. Digite apenas numeros inteiros.")

    return ler_inteiro(mensagem, minimo, maximo)


def ler_bloco_texto(titulo_campo):
    print(f"\n {titulo_campo}")
    print(" (Cole o texto abaixo. Quando terminar, digite FIM em uma linha nova e aperte ENTER)")
    linhas = []
    while True:
        linha = input()
        if linha.strip().upper() == "FIM":
            break
        linhas.append(linha)
    return "\n".join(linhas).strip()


def exibir_fluxo(fluxo_tupla):
    print("\n [FLUXO DO PROBLEMA - JUDITE]")
    partes = []
    for etapa in fluxo_tupla:
        partes.append(f"[ {etapa} ]")
    print(" " + " --> ".join(partes))


def exibir_socratico(resp_dict):
    print("\n" + "-" * 66)
    print(f" [{resp_dict['agente'].upper()}]")
    print(f" Foco: {resp_dict['diagnostico']}")
    print("\n Perguntas para pensar:")
    for i in range(len(resp_dict["perguntas"])):
        print(f"  {i + 1}. {resp_dict['perguntas'][i]}")
    if len(resp_dict["sugestoes"]) > 0:
        print("\n Sugestao:")
        for dica in resp_dict["sugestoes"]:
            print(f"  * {dica}")
    print("-" * 66)


def exibir_adversarial(auditoria_dict):
    print("\n" + "-" * 66)
    print(f" [{auditoria_dict['agente'].upper()}]")
    print(" Casos de teste que costumam derrubar o codigo:")
    casos = auditoria_dict["casos_teste"]
    for i in range(len(casos)):
        cenario, risco, como_blindar = casos[i]
        print(f"\n  Caso {i + 1}: {cenario}")
        print(f"   - Problema : {risco}")
        print(f"   - Como testar: {como_blindar}")
    print("-" * 66)


def fluxo_enunciado(sessao):
    print("\n--- ANALISAR ENUNCIADO ---")
    enunciado = ler_bloco_texto("Cole o enunciado do exercicio:")
    if enunciado == "":
        print("  Nenhum texto inserido.")
        return

    bloqueado, aviso = verificar_pedido_pronto(enunciado)
    if bloqueado:
        print("\n" + aviso)

    dados_judite = judite_decompor("Exercicio", enunciado)
    print("\n" + "=" * 66)
    print(f" [{dados_judite['agente'].upper()}] - Tema: {dados_judite['tema']}")
    exibir_fluxo(dados_judite["fluxo"])
    print("\n Passo a passo:")
    qtd_etapas = exibir_etapas(dados_judite["etapas"], 0, True)
    print(f"\n Dica da Judite: {dados_judite['dica_foco']}")
    sessao["etapas_concluidas"] += qtd_etapas

    resp_socratica = socratico_enunciado(enunciado)
    exibir_socratico(resp_socratica)
    sessao["perguntas_recebidas"] += 1

    auditoria = adversarial_auditar("", enunciado)
    exibir_adversarial(auditoria)
    sessao["testes_verificados"] += 1

    duvida = input("\n Quer perguntar alguma duvida de logica? (s/n): ").strip().lower()
    if duvida == "s":
        texto_duvida = input(" Escreva sua duvida: ").strip()
        bloqueado_d, aviso_d = verificar_pedido_pronto(texto_duvida)
        if bloqueado_d:
            print("\n" + aviso_d)
        else:
            resp_d = socratico_analisar("", "", texto_duvida, dados_judite["tema"])
            exibir_socratico(resp_d)
            sessao["perguntas_recebidas"] += 1
            print("\n Modelo de prompt se quiser pedir ajuda para outra IA sem receber resposta pronta:")
            print(gerar_prompt_ajuda(enunciado, texto_duvida))

    registrar_tentativa(sessao, "Enunciado", dados_judite["tema"], True)
    input("\n Aperte ENTER para voltar ao menu...")


def fluxo_exercicios(sessao, lista_problemas):
    print("\n--- LISTA DE EXERCICIOS ---")
    filtro = input(" Filtrar por tema (ou ENTER para ver todos): ").strip()
    if filtro != "":
        exibidos = filtrar_problemas(lista_problemas, filtro)
    else:
        exibidos = lista_problemas

    if len(exibidos) == 0:
        print("  Nenhum exercicio encontrado para esse tema.")
        return

    print("")
    for p in exibidos:
        print(f"  {p['id']:2d}. [{p['codigo']}] {p['titulo']} ({p['tema']} - {p['nivel']})")
    print("   0. Voltar")

    escolha_id = ler_inteiro("\n Digite o ID do exercicio (0 para voltar): ", 0, 12)
    if escolha_id == 0:
        return

    problema = buscar_problema_por_id(lista_problemas, escolha_id)
    if problema is None:
        print("  Exercicio nao encontrado.")
        return

    print("\n" + "=" * 66)
    print(f" {problema['codigo']} - {problema['titulo']} ({problema['tema']})")
    print(f" Enunciado: {problema['enunciado']}")
    print("=" * 66)

    exibir_fluxo(problema["fluxo"])
    print("\n Etapas sugeridas pela Judite:")
    qtd = exibir_etapas(problema["etapas"], 0, False)
    sessao["etapas_concluidas"] += qtd

    while True:
        print("\n Opcoes:")
        print("  1. Ver perguntas para pensar")
        print("  2. Testar meu codigo contra casos de borda")
        print("  0. Voltar")

        sub = ler_inteiro(" Opcao (0-2): ", 0, 2)
        if sub == 0:
            registrar_tentativa(sessao, "Exercicio", problema["titulo"], True)
            break
        elif sub == 1:
            resp = {
                "agente": "Agente Socratico",
                "diagnostico": f"Raciocinio para {problema['titulo']}.",
                "perguntas": problema["perguntas"],
                "sugestoes": ["Resolva um exemplo pequeno no papel antes de programar."]
            }
            exibir_socratico(resp)
            sessao["perguntas_recebidas"] += 1
        elif sub == 2:
            codigo = ler_bloco_texto("Cole o seu codigo Python:")
            if codigo != "":
                auditoria = adversarial_auditar(codigo, problema["enunciado"])
                for caso_tuple in problema["casos_teste"]:
                    auditoria["casos_teste"].append(caso_tuple)
                exibir_adversarial(auditoria)
                sessao["testes_verificados"] += 1


def fluxo_analisar_codigo(sessao):
    print("\n--- ANALISAR CODIGO PYTHON ---")
    codigo = ler_bloco_texto("Cole o codigo Python:")
    if codigo == "":
        print("  Nenhum codigo fornecido.")
        return

    erro = input("\n Deu alguma mensagem de erro? (ENTER se nao): ").strip()

    linhas = codigo.split("\n")
    metricas = contar_estruturas(linhas)

    print("\n [ESTRUTURA DO CODIGO]")
    print(f"  - Linhas uteis     : {metricas['total_linhas']}")
    print(f"  - Funcoes (def)    : {metricas['funcoes_def']}")
    print(f"  - Condicionais (if): {metricas['condicionais_if']}")
    print(f"  - Lacos (for/while): {metricas['lacos_for_while']}")
    print(f"  - Entradas (input) : {metricas['entradas_input']}")

    resp_soc = socratico_analisar(codigo, erro, "", "Codigo Python")
    exibir_socratico(resp_soc)
    sessao["perguntas_recebidas"] += 1

    auditoria = adversarial_auditar(codigo)
    exibir_adversarial(auditoria)
    sessao["testes_verificados"] += 1

    registrar_tentativa(sessao, "Codigo", "Analise de Codigo", True)
    input("\n Aperte ENTER para voltar ao menu...")


def main():
    imprimir_cabecalho()
    nome = input(" Digite seu nome (ou aperte ENTER): ").strip()
    if nome == "":
        nome = "Estudante"

    sessao = criar_sessao(nome)
    lista_problemas = criar_banco_problemas()

    while True:
        imprimir_cabecalho()
        print(f" Ola, {sessao['usuario']}! Escolha uma opcao:\n")

        for numero, descricao in OPCOES_MENU:
            print(f"  {numero}. {descricao}")

        print("-" * 66)
        opcao = ler_inteiro(" Escolha (0-5): ", 0, 5)

        if opcao == 0:
            print(f"\n Ate logo, {sessao['usuario']}!")
            break
        elif opcao == 1:
            fluxo_enunciado(sessao)
        elif opcao == 2:
            fluxo_exercicios(sessao, lista_problemas)
        elif opcao == 3:
            fluxo_analisar_codigo(sessao)
        elif opcao == 4:
            resultados = simular_comparacao(lista_problemas)
            exibir_comparacao(resultados)
            input("\n Aperte ENTER para voltar ao menu...")
        elif opcao == 5:
            exibir_painel_sessao(sessao)
            input("\n Aperte ENTER para voltar ao menu...")


if __name__ == "__main__":
    main()
