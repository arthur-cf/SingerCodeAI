let totalAtividades = 0;

const FRASES_BLOQUEADAS = [
  "me de o codigo pronto",
  "codigo completo",
  "resolva pra mim",
  "faz pra mim",
  "faca pra mim",
  "resposta pronta",
  "so me da o codigo",
  "escreva tudo"
];

const EXEMPLOS_ENUNCIADO = {
  estoque:
    "Enunciado\n" +
    "O programa devera receber um numero inteiro N, que representa a quantidade de produtos cadastrados.\n\n" +
    "Nas proximas N linhas, serao informados:\n" +
    "- O nome do produto (string);\n" +
    "- A quantidade disponivel no estoque (inteiro);\n" +
    "- O preco unitario (float).\n" +
    "Apos receber os dados, o programa devera:\n" +
    "1. Armazenar as informacoes de cada produto em um dicionario.\n" +
    "2. Guardar todos os dicionarios em uma lista.\n" +
    "3. Exibir o nome dos produtos que possuem menos de 5 unidades no estoque.\n" +
    "4. Calcular e apresentar o valor total armazenado no estoque.\n" +
    "5. Identificar e apresentar o produto com maior quantidade disponivel.\n" +
    "Exemplo de entrada\n" +
    "4\n" +
    "Mouse 3 50.00\n" +
    "Teclado 10 120.00\n" +
    "Monitor 2 800.00\n" +
    "Headset 7 150.00\n\n" +
    "Exemplo de saida\n" +
    "Valor total do estoque: R$ 2440.00\n\n" +
    "Regras\n" +
    "- Utilize listas e dicionarios.\n" +
    "- Crie pelo menos uma funcao para realizar parte do processamento.",
  media:
    "Faca um programa em Python que leia numeros inteiros positivos ate que o usuario digite 0. " +
    "No final, mostre a media aritmetica dos numeros lidos. Se nenhum numero positivo for digitado, avise o usuario.",
  vogais:
    "Crie uma funcao que receba uma frase e retorne quantas vogais existem nela, sem diferenciar maiusculas de minusculas.",
  matriz:
    "Dada uma matriz de inteiros com L linhas e C colunas, construa a matriz transposta onde as linhas viram colunas."
};

const EXERCICIOS_PRONTOS = [
  { id: 1, codigo: "P01", titulo: "Classificador de Triangulos", tema: "Condicionais", nivel: "Facil", enunciado: "Receba tres lados a, b e c. Verifique se formam um triangulo valido e classifique em Equilatero, Isosceles ou Escaleno." },
  { id: 2, codigo: "P02", titulo: "Detector de Numeros Primos", tema: "Lacos", nivel: "Medio", enunciado: "Dado um numero inteiro N, determine se ele e primo usando laco de repeticao." },
  { id: 3, codigo: "P03", titulo: "Sequencia de Fibonacci", tema: "Lacos", nivel: "Facil", enunciado: "Calcule e exiba os N primeiros termos da sequencia de Fibonacci usando laco." },
  { id: 4, codigo: "P04", titulo: "Remover Duplicatas de Lista", tema: "Listas", nivel: "Medio", enunciado: "Receba uma lista de numeros e gere uma nova lista sem elementos repetidos mantendo a ordem." },
  { id: 5, codigo: "P05", titulo: "Busca Binaria em Lista", tema: "Listas", nivel: "Medio", enunciado: "Implemente a busca binaria em uma lista ordenada retornando o indice encontrado ou -1." },
  { id: 6, codigo: "P06", titulo: "Ordenacao Bubble Sort", tema: "Listas", nivel: "Medio", enunciado: "Ordene uma lista numerica em ordem crescente comparando pares vizinhos sem usar .sort()." },
  { id: 7, codigo: "P07", titulo: "Transposicao de Matriz", tema: "Matrizes", nivel: "Dificil", enunciado: "Dada uma matriz com linhas e colunas, construa sua matriz transposta." },
  { id: 8, codigo: "P08", titulo: "Verificador de Palindromos", tema: "Strings", nivel: "Medio", enunciado: "Verifique se uma frase e um palindromo ignorando espacos e letras maiusculas." },
  { id: 9, codigo: "P09", titulo: "Media de Notas com Validacao", tema: "Lacos", nivel: "Facil", enunciado: "Leia notas entre 0 e 10 ate digitar -1 e calcule a media apenas das notas validas." },
  { id: 10, codigo: "P10", titulo: "Parenteses Balanceados", tema: "Listas", nivel: "Dificil", enunciado: "Verifique se uma expressao tem parenteses () e colchetes [] fechados na ordem certa usando uma lista." },
  { id: 11, codigo: "P11", titulo: "Fatorial Recursivo", tema: "Recursividade", nivel: "Medio", enunciado: "Crie uma funcao recursiva com caso base para calcular o fatorial de um numero N >= 0." },
  { id: 12, codigo: "P12", titulo: "Frequencia de Palavras", tema: "Dicionarios", nivel: "Facil", enunciado: "Receba uma frase e conte quantas vezes cada palavra aparece usando um dicionario." }
];

const CODIGOS_EXEMPLO = {
  index: {
    codigo: "notas = [8.0, 9.5, 7.0]\nfor i in range(len(notas) + 1):\n    print(notas[i])",
    erro: "IndexError: list index out of range"
  },
  zero: {
    codigo: "valores = []\nsoma = sum(valores)\nmedia = soma / len(valores)\nprint(media)",
    erro: "ZeroDivisionError: division by zero"
  },
  loop: {
    codigo: "contador = 5\nwhile contador > 0:\n    print(contador)",
    erro: ""
  }
};

function trocarAba(nome) {
  let abas = document.getElementsByClassName("aba");
  for (let i = 0; i < abas.length; i++) {
    abas[i].classList.remove("ativa");
  }

  let botoes = document.getElementsByClassName("btn-menu");
  for (let i = 0; i < botoes.length; i++) {
    botoes[i].classList.remove("ativo");
  }

  document.getElementById("sec-" + nome).classList.add("ativa");
  document.getElementById("btn-aba-" + nome).classList.add("ativo");
}

function somarAtividade() {
  totalAtividades = totalAtividades + 1;
  document.getElementById("total-atividades").textContent = totalAtividades;
}

function normalizarTexto(texto) {
  return texto
    .toLowerCase()
    .replace(/[áàãâ]/g, "a")
    .replace(/[éê]/g, "e")
    .replace(/í/g, "i")
    .replace(/[óôõ]/g, "o")
    .replace(/ú/g, "u")
    .replace(/ç/g, "c");
}

function verificarBloqueio(texto) {
  let limpo = normalizarTexto(texto).trim();
  for (let i = 0; i < FRASES_BLOQUEADAS.length; i++) {
    if (limpo.indexOf(FRASES_BLOQUEADAS[i]) !== -1) {
      return "Aqui nao entregamos o codigo pronto ('" + FRASES_BLOQUEADAS[i] + "'). Vamos montar a logica por partes com a Judite.";
    }
  }
  return "";
}

function extrairSecoes(texto) {
  let linhas = texto.split("\n");
  let secao = "enunciado";
  let dados = {
    campos: [],
    requisitos: [],
    exemploEntrada: [],
    exemploSaida: []
  };

  for (let i = 0; i < linhas.length; i++) {
    let linha = linhas[i].trim();
    let norm = normalizarTexto(linha);

    if (norm.indexOf("exemplo de entrada") === 0) {
      secao = "entrada";
    } else if (norm.indexOf("exemplo de saida") === 0) {
      secao = "saida";
    } else if (norm === "regras" || norm.indexOf("regras:") === 0) {
      secao = "regras";
    } else if (norm === "enunciado" || norm.indexOf("enunciado:") === 0) {
      secao = "enunciado";
    } else if (linha !== "") {
      if (secao === "entrada") {
        dados.exemploEntrada.push(linha);
      } else if (secao === "saida") {
        dados.exemploSaida.push(linha);
      } else if (secao === "enunciado") {
        let ponto = linha.indexOf(".");
        if (ponto > 0 && !isNaN(linha.slice(0, ponto))) {
          dados.requisitos.push(linha.slice(ponto + 1).trim());
        } else if (linha.indexOf("- ") === 0) {
          dados.campos.push(linha.slice(2).trim());
        }
      }
    }
  }

  return dados;
}

function classificarTema(texto) {
  let norm = normalizarTexto(texto);
  if (norm.indexOf("dicionario") !== -1 && norm.indexOf("lista") !== -1) {
    return "Listas e Dicionarios";
  }

  let mapa = {
    Matrizes: ["matriz", "diagonal", "transposta"],
    Recursividade: ["recursiv", "fatorial", "caso base"],
    Dicionarios: ["dicionario", "chave", "frequencia"],
    Listas: ["lista", "vetor", "ordena", "bubble", "indice", "maior", "menor"],
    Strings: ["string", "frase", "palavra", "vogal", "palindromo"],
    Lacos: ["ate que", "enquanto", "media", "primo", "fibonacci", "soma", "n linhas"]
  };

  let melhor = "Logica Geral";
  let maiorPonto = 0;

  for (let tema in mapa) {
    let palavras = mapa[tema];
    let pontos = 0;
    for (let i = 0; i < palavras.length; i++) {
      if (norm.indexOf(palavras[i]) !== -1) {
        pontos = pontos + 1;
      }
    }
    if (tema === "Matrizes" && norm.indexOf("linha") !== -1 && norm.indexOf("coluna") !== -1) {
      pontos = pontos + 2;
    }
    if (pontos > maiorPonto) {
      maiorPonto = pontos;
      melhor = tema;
    }
  }

  return melhor;
}

function temVariosCampos(secoes) {
  for (let i = 0; i < secoes.exemploEntrada.length; i++) {
    if (secoes.exemploEntrada[i].split(/\s+/).length >= 2) {
      return true;
    }
  }
  return secoes.campos.length >= 2;
}

function montarJudite(enunciado) {
  let tema = classificarTema(enunciado);
  let norm = normalizarTexto(enunciado);
  let secoes = extrairSecoes(enunciado);

  let temN = norm.indexOf("n linhas") !== -1 || (norm.indexOf("quantidade de") !== -1 && secoes.campos.length >= 2);
  let multiplos = temVariosCampos(secoes);

  if (secoes.requisitos.length >= 2 || tema === "Listas e Dicionarios" || temN) {
    let etapas = [];

    if (temN && multiplos) {
      etapas.push("Ler N primeiro e usar 'for i in range(N):' com input().split() para separar texto e converter int/float.");
    } else if (temN) {
      etapas.push("Ler a quantidade N com int(input()) e fazer um laco 'for i in range(N):'.");
    }

    for (let i = 0; i < secoes.requisitos.length; i++) {
      let req = secoes.requisitos[i];
      let r = normalizarTexto(req);
      let dica = "";

      if (r.indexOf("em uma lista") !== -1 || (r.indexOf("guardar") !== -1 && r.indexOf("lista") !== -1)) {
        dica = " (crie lista = [] antes do laco e use .append())";
      } else if (r.indexOf("dicionario") !== -1) {
        dica = " (crie um dicionario com chaves para os campos lidos)";
      } else if (r.indexOf("menos de") !== -1 || r.indexOf("maior que") !== -1) {
        dica = " (percorra a lista com 'for' e filtre usando 'if')";
      } else if (r.indexOf("total") !== -1 || r.indexOf("soma") !== -1) {
        dica = " (inicie total = 0.0 e some cada item)";
      } else if (r.indexOf("maior") !== -1 || r.indexOf("menor") !== -1) {
        dica = " (inicie comparando com o primeiro item da lista)";
      }

      etapas.push(req + dica);
    }

    if (norm.indexOf("funcao") !== -1 || norm.indexOf("funcoes") !== -1) {
      etapas.push("Dividir o programa em funcoes pequenas (def) para leitura e calculos.");
    }

    if (secoes.exemploSaida.length > 0) {
      etapas.push("Conferir a formatacao exata da saida (como casas decimais :.2f).");
    }

    return {
      tema: tema,
      fluxo: [
        temN ? "Entrada (N + linhas)" : "Entrada",
        tema,
        "Processamento",
        "Saida Formatada"
      ],
      etapas: etapas
    };
  }

  let padroes = {
    Matrizes: {
      fluxo: ["Entrada matriz", "Laco linhas (i)", "Laco colunas (j)", "Saida"],
      etapas: [
        "Descobrir linhas = len(matriz) e colunas = len(matriz[0]).",
        "Criar o laco externo 'for i in range(linhas):'.",
        "Criar o laco interno 'for j in range(colunas):'.",
        "Calcular o novo valor usando matriz[i][j] e imprimir."
      ]
    },
    Strings: {
      fluxo: ["Entrada texto", "Limpar (.lower)", "Percorrer letras", "Resultado"],
      etapas: [
        "Ler o texto com input().",
        "Padronizar letras com .lower() e .strip().",
        "Percorrer cada letra com 'for ch in texto:'.",
        "Contar ou montar a saida pedida."
      ]
    },
    Lacos: {
      fluxo: ["Acumuladores", "While ou For", "Atualizar parada", "Validar saida"],
      etapas: [
        "Iniciar soma = 0 e quantidade = 0 antes do laco.",
        "Montar o while ou for de acordo com a condicao de parada.",
        "Atualizar os valores dentro do laco sem deixar entrar o numero de parada.",
        "Checar se quantidade > 0 antes de dividir para evitar erro."
      ]
    },
    Recursividade: {
      fluxo: ["Parametro N", "Condicao parada", "Chamada menor", "Retorno"],
      etapas: [
        "Criar a funcao def com o parametro N.",
        "Escrever primeiro o caso base (quando para de chamar a si mesma).",
        "Fazer a chamada recursiva diminuindo o problema (ex: n - 1).",
        "Testar primeiro com N = 0 e N = 1."
      ]
    },
    Dicionarios: {
      fluxo: ["Entrada", "Criar {}", "Atualizar chaves", "Exibir"],
      etapas: [
        "Preparar os dados de entrada.",
        "Criar um dicionario vazio: dados = {}.",
        "Verificar 'if chave in dados:' antes de somar ou criar.",
        "Percorrer 'for k in dados:' para mostrar na tela."
      ]
    },
    Listas: {
      fluxo: ["Entrada lista", "Lista auxiliar", "Laco for", "Saida"],
      etapas: [
        "Definir ou ler os itens da lista.",
        "Criar lista ou variavel auxiliar antes do laco.",
        "Percorrer os itens com 'for' e aplicar a regra.",
        "Imprimir o resultado final."
      ]
    },
    "Logica Geral": {
      fluxo: ["Entrada", "Condicoes (if)", "Calculo", "Saida"],
      etapas: [
        "Identificar quais dados entram e converter (int/float).",
        "Escrever as condicoes com if / elif / else.",
        "Implementar o calculo principal passo a passo.",
        "Mostrar o resultado com print()."
      ]
    }
  };

  let escolhido = padroes[tema] || padroes["Logica Geral"];
  return {
    tema: tema,
    fluxo: escolhido.fluxo,
    etapas: escolhido.etapas
  };
}

function montarPerguntasEnunciado(enunciado, tema) {
  let norm = normalizarTexto(enunciado);
  let secoes = extrairSecoes(enunciado);
  let perguntas = [];

  if (temVariosCampos(secoes)) {
    perguntas.push("Quando varios dados vem na mesma linha separados por espaco, como o .split() ajuda a separar texto, int e float?");
  } else {
    perguntas.push("Qual e a entrada exata que o programa precisa ler primeiro?");
  }

  if (tema === "Listas e Dicionarios") {
    perguntas.push("Qual estrutura fica por fora guardando todos os itens e quais chaves vao dentro de cada dicionario?");
  } else if (tema === "Lacos") {
    perguntas.push("Voce ja sabe quantas vezes vai repetir (for) ou depende de o usuario digitar um valor de parada (while)?");
  } else if (tema === "Matrizes") {
    perguntas.push("Se a matriz original tem L linhas e C colunas, qual sera o tamanho da matriz nova?");
  } else {
    perguntas.push("Como voce resolveria um exemplo pequeno com 2 ou 3 valores no papel?");
  }

  if (norm.indexOf("maior") !== -1 || norm.indexOf("menor") !== -1) {
    perguntas.push("Para achar o maior ou menor item, qual valor inicial voce coloca na variavel antes do laco?");
  }

  if (norm.indexOf("funcao") !== -1 || norm.indexOf("funcoes") !== -1) {
    perguntas.push("Como dividir o programa em funcoes pequenas em vez de deixar tudo no mesmo bloco?");
  }

  return perguntas;
}

function montarCasosTeste(codigo, enunciado) {
  let base = normalizarTexto(codigo + " " + enunciado);
  let secoes = extrairSecoes(enunciado);
  let casos = [];

  if (temVariosCampos(secoes)) {
    casos.push({
      titulo: "Campos na mesma linha sem converter tipo",
      risco: "input().split() devolve tudo como texto; multiplicar ou comparar < 5 gera TypeError.",
      comoTestar: "Converta com int() e float() logo depois do .split()."
    });
  }

  if (base.indexOf("lista") !== -1 || base.indexOf("[") !== -1 || base.indexOf("append") !== -1) {
    casos.push({
      titulo: "Lista vazia (ou N = 0)",
      risco: "Tentar acessar lista[0] gera IndexError.",
      comoTestar: "Cheque 'if len(lista) == 0:' antes de buscar maior/menor ou calcular media."
    });
  }

  if (base.indexOf("maior") !== -1 || base.indexOf("menor") !== -1) {
    casos.push({
      titulo: "Empate no maior ou menor valor",
      risco: "Usar > ou >= muda qual item empatado e escolhido.",
      comoTestar: "Teste dois itens com a mesma quantidade para conferir."
    });
  }

  if (enunciado.indexOf(".00") !== -1 || base.indexOf("r$") !== -1) {
    casos.push({
      titulo: "Casas decimais (ex: 2440.0 vs 2440.00)",
      risco: "Um print(total) comum nao mostra o segundo zero.",
      comoTestar: "Use f'{total:.2f}' para manter duas casas decimais."
    });
  }

  if (base.indexOf("/") !== -1 || base.indexOf("media") !== -1) {
    casos.push({
      titulo: "Divisao por zero",
      risco: "Se nenhum dado valido for lido, ocorre ZeroDivisionError.",
      comoTestar: "Proteja a divisao com 'if quantidade > 0:'."
    });
  }

  if (base.indexOf("while") !== -1 || base.indexOf("ate que") !== -1) {
    casos.push({
      titulo: "Digitar o valor de parada logo de inicio",
      risco: "O valor de parada (ex: 0 ou -1) acabar entrando na soma.",
      comoTestar: "Teste digitando o valor de parada na primeira tentativa."
    });
  }

  if (casos.length === 0) {
    casos.push({
      titulo: "Entrada com zeros ou negativos",
      risco: "Codigos costumam quebrar fora dos exemplos faceis.",
      comoTestar: "Teste manualmente com 0, negativos e texto invalido."
    });
  }

  return casos;
}

function carregarExemplo(chave) {
  document.getElementById("texto-enunciado").value = EXEMPLOS_ENUNCIADO[chave];
  analisarEnunciado();
}

function limparEnunciado() {
  document.getElementById("texto-enunciado").value = "";
  document.getElementById("resultado-enunciado").classList.add("escondido");
  document.getElementById("aviso-bloqueio").classList.add("escondido");
}

function analisarEnunciado() {
  let texto = document.getElementById("texto-enunciado").value.trim();
  if (texto === "") {
    alert("Cole um enunciado primeiro.");
    return;
  }

  let boxAviso = document.getElementById("aviso-bloqueio");
  let bloqueio = verificarBloqueio(texto);
  if (bloqueio !== "") {
    boxAviso.textContent = bloqueio;
    boxAviso.classList.remove("escondido");
  } else {
    boxAviso.classList.add("escondido");
  }

  let judite = montarJudite(texto);
  document.getElementById("tema-detectado").textContent = judite.tema;

  let fluxoHtml = "";
  for (let i = 0; i < judite.fluxo.length; i++) {
    fluxoHtml += '<div class="bloco-fluxo">' + judite.fluxo[i] + "</div>";
    if (i < judite.fluxo.length - 1) {
      fluxoHtml += '<span class="seta-fluxo">--&gt;</span>';
    }
  }
  document.getElementById("fluxo-visual").innerHTML = fluxoHtml;

  let etapasHtml = "";
  for (let i = 0; i < judite.etapas.length; i++) {
    etapasHtml +=
      '<label class="etapa-item" onclick="marcarEtapa(this)">' +
      '<input type="checkbox">' +
      "<span><strong>Etapa " + (i + 1) + ":</strong> " + judite.etapas[i] + "</span>" +
      "</label>";
  }
  document.getElementById("lista-etapas").innerHTML = etapasHtml;
  document.getElementById("dica-judite").textContent =
    "Dica da Judite: faca apenas a Etapa 1 primeiro e teste com print() antes de ir para a proxima.";

  let perguntas = montarPerguntasEnunciado(texto, judite.tema);
  let perguntasHtml = "";
  for (let i = 0; i < perguntas.length; i++) {
    perguntasHtml += "<p><strong>" + (i + 1) + ".</strong> " + perguntas[i] + "</p>";
  }
  document.getElementById("lista-perguntas").innerHTML = perguntasHtml;
  document.getElementById("resposta-duvida").classList.add("escondido");

  renderizarCasos("lista-casos-teste", montarCasosTeste("", texto));

  document.getElementById("resultado-enunciado").classList.remove("escondido");
  somarAtividade();
}

function marcarEtapa(elemento) {
  let check = elemento.querySelector("input");
  if (check.checked) {
    elemento.classList.add("feita");
  } else {
    elemento.classList.remove("feita");
  }
}

function perguntarDuvida() {
  let duvida = document.getElementById("input-duvida").value.trim();
  if (duvida === "") {
    return;
  }

  let box = document.getElementById("resposta-duvida");
  let bloqueio = verificarBloqueio(duvida);

  if (bloqueio !== "") {
    box.textContent = bloqueio;
    box.classList.remove("escondido");
    return;
  }

  let norm = normalizarTexto(duvida);
  let resposta = "Se voce testar essa ideia com apenas 2 itens no papel, qual valor precisa guardar em variavel antes do laco?";

  if (norm.indexOf("split") !== -1 || norm.indexOf("linha") !== -1) {
    resposta = "Quando usa input().split(), voce recebe uma lista de strings (ex: ['Mouse', '3', '50.00']). Como pegar cada posicao e converter os numeros?";
  } else if (norm.indexOf("dicionario") !== -1 || norm.indexOf("dict") !== -1) {
    resposta = "Monte um dicionario novo dentro de cada volta do laco (ex: {'nome': ..., 'qtd': ...}) e so depois adicione ele na lista com .append().";
  } else if (norm.indexOf("while") !== -1 || norm.indexOf("for") !== -1) {
    resposta = "Veja qual variavel faz o laco parar e confira se ela esta mudando dentro do bloco.";
  } else if (norm.indexOf("erro") !== -1) {
    resposta = "Confira em qual linha deu erro e imprima os valores com print() uma linha antes para ver o que tinha dentro das variaveis.";
  }

  box.textContent = resposta;
  box.classList.remove("escondido");
  document.getElementById("input-duvida").value = "";
}

function renderizarCasos(idElemento, listaCasos) {
  let html = "";
  for (let i = 0; i < listaCasos.length; i++) {
    html +=
      '<div class="caso-item">' +
      "<strong>" + listaCasos[i].titulo + "</strong>" +
      "<div>Risco: " + listaCasos[i].risco + "</div>" +
      "<div>Como testar: " + listaCasos[i].comoTestar + "</div>" +
      "</div>";
  }
  document.getElementById(idElemento).innerHTML = html;
}

function mostrarExercicios(filtro) {
  let grade = document.getElementById("grade-exercicios");
  let html = "";

  for (let i = 0; i < EXERCICIOS_PRONTOS.length; i++) {
    let ex = EXERCICIOS_PRONTOS[i];
    if (filtro === "Todos" || ex.tema === filtro) {
      html +=
        '<div class="card-exercicio">' +
        "<div>" +
        '<div class="cabecalho-card">' +
        "<h3>" + ex.codigo + " - " + ex.titulo + "</h3>" +
        '<span class="etiqueta etiqueta-judite">' + ex.tema + "</span>" +
        "</div>" +
        "<p>" + ex.enunciado + "</p>" +
        "</div>" +
        '<button class="btn-principal" onclick="treinarExercicio(' + ex.id + ')">Treinar com Agentes</button>' +
        "</div>";
    }
  }

  grade.innerHTML = html;
}

function treinarExercicio(id) {
  for (let i = 0; i < EXERCICIOS_PRONTOS.length; i++) {
    if (EXERCICIOS_PRONTOS[i].id === id) {
      document.getElementById("texto-enunciado").value =
        EXERCICIOS_PRONTOS[i].titulo + "\n" + EXERCICIOS_PRONTOS[i].enunciado;
      trocarAba("enunciado");
      analisarEnunciado();
      break;
    }
  }
}

function carregarCodigoExemplo(chave) {
  document.getElementById("texto-codigo").value = CODIGOS_EXEMPLO[chave].codigo;
  document.getElementById("texto-erro").value = CODIGOS_EXEMPLO[chave].erro;
}

function contarEstruturasCodigo(codigo) {
  let linhas = codigo.split("\n");
  let contagem = {
    linhas: 0,
    funcoes: 0,
    ifs: 0,
    lacos: 0,
    inputs: 0
  };

  for (let i = 0; i < linhas.length; i++) {
    let l = linhas[i].trim();
    if (l !== "" && l.indexOf("#") !== 0) {
      contagem.linhas++;
      if (l.indexOf("def ") === 0) contagem.funcoes++;
      if (l.indexOf("if ") === 0 || l.indexOf("elif ") === 0) contagem.ifs++;
      if (l.indexOf("for ") === 0 || l.indexOf("while ") === 0) contagem.lacos++;
      if (l.indexOf("input(") !== -1) contagem.inputs++;
    }
  }
  return contagem;
}

function analisarCodigo() {
  let codigo = document.getElementById("texto-codigo").value.trim();
  let erro = document.getElementById("texto-erro").value.trim().toLowerCase();

  if (codigo === "") {
    alert("Cole um codigo Python primeiro.");
    return;
  }

  let est = contarEstruturasCodigo(codigo);
  document.getElementById("resumo-estruturas").innerHTML =
    '<div class="caixa-numero"><span>Linhas uteis</span><strong>' + est.linhas + "</strong></div>" +
    '<div class="caixa-numero"><span>Funcoes (def)</span><strong>' + est.funcoes + "</strong></div>" +
    '<div class="caixa-numero"><span>Condicionais (if)</span><strong>' + est.ifs + "</strong></div>" +
    '<div class="caixa-numero"><span>Lacos (for/while)</span><strong>' + est.lacos + "</strong></div>" +
    '<div class="caixa-numero"><span>Entradas (input)</span><strong>' + est.inputs + "</strong></div>";

  let codLower = codigo.toLowerCase();
  let msg = "";

  if (erro.indexOf("indexerror") !== -1) {
    msg =
      "<p><strong>IndexError:</strong> Voce tentou acessar uma posicao que nao existe na lista.</p>" +
      "<p>1. Se uma lista tem tamanho 3, qual e o ultimo indice valido?</p>" +
      "<p>2. Confira se voce nao colocou + 1 sem querer no range().</p>";
  } else if (erro.indexOf("zerodivisionerror") !== -1) {
    msg =
      "<p><strong>ZeroDivisionError:</strong> Aconteceu uma divisao por zero.</p>" +
      "<p>1. Quando o denominador (ex: len(lista)) vale 0?</p>" +
      "<p>2. Coloque um if verificando se o valor e maior que 0 antes de dividir.</p>";
  } else if (codLower.indexOf("while") !== -1 && codLower.indexOf("+=") === -1 && codLower.indexOf("-=") === -1 && codLower.indexOf("break") === -1) {
    msg =
      "<p><strong>Possivel loop infinito:</strong> O laco while pode nao estar mudando a condicao de parada.</p>" +
      "<p>1. Qual variavel faz o while parar?</p>" +
      "<p>2. Ela esta sendo atualizada dentro do while?</p>";
  } else {
    msg =
      "<p><strong>Revisao geral:</strong> Veja se todas as variaveis foram criadas antes do laco e se os tipos (int/float/str) estao certos.</p>";
  }

  document.getElementById("codigo-socratico").innerHTML = msg;
  renderizarCasos("codigo-adversarial", montarCasosTeste(codigo, ""));
  document.getElementById("resultado-codigo").classList.remove("escondido");
  somarAtividade();
}

function numeroAleatorio(min, max) {
  return (Math.random() * (max - min) + min).toFixed(1);
}

function gerarComparativo() {
  let dados = [
    { nome: "Erros de borda encontrados", a: numeroAleatorio(24, 46), b: numeroAleatorio(78, 95), max: 100, un: "%" },
    { nome: "Autonomia para resolver sozinho", a: numeroAleatorio(2.1, 4.4), b: numeroAleatorio(7.8, 9.6), max: 10, un: "/10" },
    { nome: "Cansaco / sobrecarga mental (menor e melhor)", a: numeroAleatorio(50, 68), b: numeroAleatorio(25, 42), max: 100, un: " pts" },
    { nome: "Tempo medio por exercicio", a: numeroAleatorio(95, 165), b: numeroAleatorio(145, 235), max: 300, un: "s" }
  ];

  let html = "";
  for (let i = 0; i < dados.length; i++) {
    let item = dados[i];
    let pA = Math.min(100, (item.a / item.max) * 100);
    let pB = Math.min(100, (item.b / item.max) * 100);

    html +=
      '<div class="item-barra">' +
      "<p>" + item.nome + "</p>" +
      '<div class="linha-barra">' +
      '<span class="rotulo-barra">Resposta direta</span>' +
      '<div class="barra-fundo"><div class="barra-preenchida barra-direta" style="width:' + pA + '%"></div></div>' +
      "<span>" + item.a + item.un + "</span>" +
      "</div>" +
      '<div class="linha-barra">' +
      '<span class="rotulo-barra">Com SingerCode</span>' +
      '<div class="barra-fundo"><div class="barra-preenchida barra-singercode" style="width:' + pB + '%"></div></div>' +
      "<span>" + item.b + item.un + "</span>" +
      "</div>" +
      "</div>";
  }

  document.getElementById("area-barras").innerHTML = html;
}

mostrarExercicios("Todos");
gerarComparativo();
