def criar_sessao(nome_usuario="Estudante"):
    return {
        "usuario": nome_usuario,
        "tentativas": [],
        "perguntas_recebidas": 0,
        "testes_verificados": 0,
        "etapas_concluidas": 0
    }


def registrar_tentativa(sessao, tipo, titulo, concluido=True):
    registro = {
        "numero": len(sessao["tentativas"]) + 1,
        "tipo": tipo,
        "titulo": titulo,
        "status": "Concluido" if concluido else "Em andamento"
    }
    sessao["tentativas"].append(registro)


def contar_tentativas(tentativas, tipo_procurado, indice=0):
    if indice >= len(tentativas):
        return 0
    atual = 1 if tentativas[indice]["tipo"] == tipo_procurado else 0
    return atual + contar_tentativas(tentativas, tipo_procurado, indice + 1)


def exibir_painel_sessao(sessao):
    print("\n" + "=" * 65)
    print(f" HISTORICO DA SESSAO: {sessao['usuario']}")
    print("=" * 65)
    print(f" Atividades registradas       : {len(sessao['tentativas'])}")
    print(f" Perguntas recebidas          : {sessao['perguntas_recebidas']}")
    print(f" Casos de teste analisados    : {sessao['testes_verificados']}")
    print(f" Etapas da Judite concluidas  : {sessao['etapas_concluidas']}")

    enunciados = contar_tentativas(sessao["tentativas"], "Enunciado")
    exercicios = contar_tentativas(sessao["tentativas"], "Exercicio")
    codigos = contar_tentativas(sessao["tentativas"], "Codigo")

    print("\n Por categoria:")
    print(f"  - Enunciados colados : {enunciados}")
    print(f"  - Lista de exercicios: {exercicios}")
    print(f"  - Analises de codigo : {codigos}")

    if len(sessao["tentativas"]) > 0:
        print("\n Atividades recentes:")
        for item in sessao["tentativas"]:
            print(f"  #{item['numero']} [{item['tipo']}] {item['titulo']} -> {item['status']}")
    else:
        print("\n Nenhuma atividade registrada ainda.")
    print("=" * 65)
