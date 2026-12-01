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
    contar_estruturas,
    adversarial_auditar
)
from sessao import (
    criar_sessao,
    registrar_tentativa,
    contar_tentativas
)
from comparativo import (
    somar_recursivo,
    calcular_media,
    simular_comparacao,
    resumir_resultados
)


def testar_bloqueio_codigo_pronto():
    bloqueado, msg = verificar_pedido_pronto("Por favor, me de o codigo pronto desse exercicio")
    assert bloqueado is True
    assert "AVISO" in msg

    livre, _ = verificar_pedido_pronto("Como comeco a ler uma lista em Python?")
    assert livre is False


def testar_banco_problemas():
    problemas = criar_banco_problemas()
    assert len(problemas) == 12

    achado = buscar_problema_por_id(problemas, 5)
    assert achado is not None
    assert achado["codigo"] == "P05"

    nao_achado = buscar_problema_por_id(problemas, 99)
    assert nao_achado is None

    listas = filtrar_problemas(problemas, "Listas")
    assert len(listas) >= 3


def testar_judite():
    dados = judite_decompor(
        "Media Positivos",
        "Leia varios numeros inteiros ate que zero seja digitado e calcule a media."
    )
    assert dados["agente"] == "Judite"
    assert len(dados["fluxo"]) == 4
    assert len(dados["etapas"]) == 4

    qtd = exibir_etapas(dados["etapas"], 0, False)
    assert qtd == 4


def testar_socratico_e_adversarial():
    soc = socratico_analisar(
        "for i in range(len(lista) + 1): print(lista[i])",
        "IndexError: list index out of range",
        "",
        "Listas"
    )
    assert len(soc["perguntas"]) >= 1
    assert "def " not in "\n".join(soc["perguntas"])

    adv = adversarial_auditar("soma / len(lista)", "media de uma lista")
    assert len(adv["casos_teste"]) >= 2


def testar_contagem_codigo():
    codigo = (
        "def soma(a, b):\n"
        "    if a > 0:\n"
        "        for i in range(b):\n"
        "            a += 1\n"
        "    return a"
    )
    res = contar_estruturas(codigo.split("\n"))
    assert res["funcoes_def"] == 1
    assert res["condicionais_if"] == 1
    assert res["lacos_for_while"] == 1


def testar_sessao_e_comparacao():
    sessao = criar_sessao("Teste")
    registrar_tentativa(sessao, "Enunciado", "Media", True)
    registrar_tentativa(sessao, "Exercicio", "Triangulos", True)
    assert contar_tentativas(sessao["tentativas"], "Enunciado") == 1

    assert somar_recursivo([10, 20, 30]) == 60.0
    assert calcular_media([10, 20, 30]) == 20.0

    problemas = criar_banco_problemas()
    sim = simular_comparacao(problemas)
    resumo = resumir_resultados(sim)
    media_a, media_b = resumo["casos_borda_pct"]
    assert media_b > media_a


def testar_enunciado_produtos():
    enunciado = (
        "Enunciado\n"
        "O programa devera receber um numero inteiro N.\n"
        "Nas proximas N linhas, serao informados:\n"
        "- O nome do produto (string);\n"
        "- A quantidade disponivel no estoque (inteiro);\n"
        "- O preco unitario (float).\n"
        "1. Armazenar as informacoes de cada produto em um dicionario.\n"
        "2. Guardar todos os dicionarios em uma lista.\n"
        "3. Exibir o nome dos produtos que possuem menos de 5 unidades no estoque.\n"
        "4. Calcular e apresentar o valor total armazenado no estoque.\n"
        "5. Identificar e apresentar o produto com maior quantidade disponivel.\n"
        "Exemplo de entrada\n"
        "4\n"
        "Mouse 3 50.00\n"
        "Exemplo de saida\n"
        "Valor total do estoque: R$ 2440.00\n"
        "Regras\n"
        "- Crie pelo menos uma funcao para realizar parte do processamento."
    )
    judite = judite_decompor("Estoque", enunciado)
    assert judite["tema"] == "Listas e Dicionarios"
    assert len(judite["etapas"]) >= 6

    adv = adversarial_auditar("", enunciado)
    assert len(adv["casos_teste"]) >= 4


def rodar_testes():
    testes = (
        ("Bloqueio de codigo pronto", testar_bloqueio_codigo_pronto),
        ("Banco de problemas", testar_banco_problemas),
        ("Judite", testar_judite),
        ("Socratico e Adversarial", testar_socratico_e_adversarial),
        ("Contagem de estruturas", testar_contagem_codigo),
        ("Sessao e comparacao", testar_sessao_e_comparacao),
        ("Enunciado de estoque", testar_enunciado_produtos),
    )

    for nome, fn in testes:
        fn()
        print(f"[OK] {nome}")

    print("\nTodos os 7 testes passaram.")


if __name__ == "__main__":
    rodar_testes()
