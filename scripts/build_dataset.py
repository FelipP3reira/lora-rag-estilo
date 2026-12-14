"""Monta dados/estilo_felipe.jsonl a partir dos posts do LinkedIn e dos READMEs do GitHub."""
import json
import random
import re
import sys
from pathlib import Path

# Uso: python scripts/build_dataset.py   (a partir da raiz do repositório)
RAIZ = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
DADOS_BRUTOS = RAIZ / "dados" / "brutos"
SAIDA = RAIZ / "dados"
SAIDA.mkdir(parents=True, exist_ok=True)

PT = re.compile(r"\b(não|que|para|com|é|uma|isso|quando)\b", re.I)

# ----------------------------------------------------------------------------
# 1. LinkedIn: um pedido por post (o texto do post é a resposta)
# ----------------------------------------------------------------------------
PEDIDOS_POSTS = {
    0: "Escreva um post para o LinkedIn sobre o cardápio digital em 3D com realidade aumentada que você construiu para restaurantes.",
    1: "Escreva um post para o LinkedIn contando que você fez testes de inglês e foi avaliado no nível C1.",
    3: "Escreva um post para o LinkedIn sobre a sua plataforma bancária, que agora paga boleto por foto usando IA para ler o documento.",
    5: "Escreva um post para o LinkedIn anunciando que você terminou uma plataforma bancária integrada a um motor de crédito.",
    6: "Escreva um post para o LinkedIn sobre a skill que você criou para avaliar se uma mudança de prompt realmente melhorou um sistema com LLM.",
    7: "Escreva um post para o LinkedIn sobre o monitor de uptime que você construiu para as suas próprias APIs.",
    8: "Escreva um post para o LinkedIn sobre o cache que você escreveu do zero em Python e o bug que ele revelou.",
    9: "Escreva um post para o LinkedIn sobre o gateway de pagamentos com Stripe e PIX que você construiu.",
    10: "Escreva um post curto para o LinkedIn divulgando o seu portfólio.",
    11: "Escreva um post para o LinkedIn sobre o serviço de notificações multicanal que você construiu.",
    12: "Escreva um post para o LinkedIn sobre o gerenciador de tarefas com dependências e recorrência que você construiu em Laravel.",
    13: "Escreva um post para o LinkedIn sobre o chatbot com RAG que você construiu e o limiar de similaridade que estava errado.",
    14: "Escreva um post para o LinkedIn sobre a fila de jobs que você escreveu do zero sobre Redis.",
    15: "Comente no LinkedIn a sua opinião sobre vagas júnior que exigem experiência de pleno.",
    16: "Escreva um post para o LinkedIn sobre o serviço de upload de arquivos seguro que você construiu em Node.",
    17: "Escreva um post para o LinkedIn sobre o encurtador de URLs que você construiu pensando em escala.",
    18: "Escreva um post para o LinkedIn sobre o sistema de autenticação com JWT que você construiu.",
    19: "Escreva um post para o LinkedIn sobre a API REST de locadora de equipamentos que você construiu.",
    20: "Escreva um post para o LinkedIn sobre o classificador de imagens com TensorFlow.js que roda no navegador.",
    21: "Escreva um post para o LinkedIn sobre a sua participação no ANPTECH Summit 26.",
    22: "Escreva um post para o LinkedIn sobre a conclusão do curso Formação Cientista de Dados.",
}


def limpar_post(texto: str) -> str:
    if "\n----\n" in texto:  # post bilíngue: fica só a parte em português
        texto = texto.split("\n----\n", 1)[1]
    texto = texto.replace("**", "").replace("​", "")
    linhas = []
    for linha in texto.split("\n"):
        linha = re.sub(r"^>\s?", "", linha).rstrip()
        if re.fullmatch(r"(\+ \d+|\d+|👉|Repo:|Demo:)\s*", linha.strip()):
            continue
        linhas.append(linha)
    texto = "\n".join(linhas)
    texto = re.sub(r"\(\s*I'm", "I'm", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    return texto.strip()


posts = json.loads((DADOS_BRUTOS / "linkedin_posts.json").read_text())
exemplos = []
for indice, pedido in PEDIDOS_POSTS.items():
    exemplos.append({"instrucao": pedido, "resposta": limpar_post(posts[indice]), "fonte": f"linkedin:post_{indice:02d}"})

# ----------------------------------------------------------------------------
# 2. GitHub: cada seção de README vira uma pergunta sobre aquela decisão
# ----------------------------------------------------------------------------
NOMES = {
    "APi_Rest": "API REST de locação de equipamentos",
    "Chatbot": "Chatbot com RAG",
    "Core_Credito": "Core de Crédito",
    "Encurtador_URLs": "Encurtador de URLs",
    "Gateway_Pagamentos": "Gateway de Pagamentos",
    "Gerenciador_Tarefas": "Gerenciador de Tarefas",
    "Monitoramento_APIs": "Monitor de APIs",
    "Plataforma_Bancaria": "Plataforma Bancária",
    "portfolio": "portfólio",
    "Sistema_Autenticacao": "Sistema de Autenticação",
    "Sistema_Cache": "Sistema de Cache",
    "Sistema_Filas": "Sistema de Filas",
    "Sistema_Notificacoes": "Sistema de Notificações",
    "Sistema_Upload_Arquivos": "Sistema de Upload de Arquivos",
}
MODELOS_PERGUNTA = [
    'No projeto {p}, explique: "{h}".',
    'Fale sobre "{h}" no {p}.',
    'Como você explicaria a parte "{h}" do {p}?',
    'Qual foi o raciocínio por trás de "{h}" no {p}?',
]
TITULOS_IGNORADOS = re.compile(r"^(stack|como rodar|testes?|qualidade|status|roadmap|licen|pré-requisitos|estrutura|endpoints|variáveis)", re.I)


def juntar_linhas(bloco: str) -> str:
    """Os READMEs quebram linha a cada ~90 colunas; reconstrói os parágrafos."""
    saida = []
    for linha in bloco.split("\n"):
        linha = linha.strip()
        if not linha:
            continue
        if linha.startswith(("- ", "• ", "→ ")) or re.match(r"^\d+\. ", linha) or not saida:
            saida.append(linha)
        else:
            saida[-1] += " " + linha
    texto = "\n".join(saida).replace("**", "").replace("`", "")
    return re.sub(r"^\[x\] ", "", texto, flags=re.M)


def cortar(texto: str, limite: int = 1400) -> str:
    if len(texto) <= limite:
        return texto
    corte = texto[:limite]
    fim = max(corte.rfind(". "), corte.rfind(".\n"))
    return corte[: fim + 1] if fim > 300 else corte


aleatorio = random.Random(42)
bruto = (DADOS_BRUTOS / "github_readmes.txt").read_text()
partes = re.split(r"=====REPO (\S+)=====\n", bruto)[1:]
for repo, corpo in zip(partes[::2], partes[1::2]):
    descricao = re.match(r"DESC: (.*)", corpo)
    descricao = descricao.group(1).strip() if descricao else ""
    nome = NOMES.get(repo)
    if nome and descricao and PT.search(descricao):
        exemplos.append({"instrucao": f"Descreva em uma frase o projeto {nome}.", "resposta": descricao, "fonte": f"github:{repo}:descricao"})
    if not nome:
        continue
    secoes = re.split(r"^#{1,4} (.+)$", corpo, flags=re.M)
    introducao = juntar_linhas(secoes[0].split("\n", 1)[1] if "\n" in secoes[0] else "")
    if len(introducao) > 150 and len(PT.findall(introducao)) >= 3:
        exemplos.append({"instrucao": f"Apresente o projeto {nome}: o que ele é e qual problema ele resolve.", "resposta": cortar(introducao), "fonte": f"github:{repo}:introducao"})
    for titulo, texto in zip(secoes[1::2], secoes[2::2]):
        titulo = titulo.strip().strip("*")
        texto = juntar_linhas(texto)
        if TITULOS_IGNORADOS.match(titulo) or len(texto) < 220 or len(PT.findall(texto)) < 4 or texto[0].islower():
            continue
        pergunta = aleatorio.choice(MODELOS_PERGUNTA).format(p=nome, h=titulo)
        exemplos.append({"instrucao": pergunta, "resposta": cortar(texto), "fonte": f"github:{repo}:{titulo[:40]}"})

# README do teste de estágio: o texto mais "cru" e sem revisão que existe
estagio = re.split(r"=====REPO TreinamentoEst-gio-de-Dev-ES=====\n", bruto)[1]
estagio = estagio.split("\n", 1)[1].replace("# Teste de estagio para Enter Science\n", "")
estagio = estagio.split("Mas vamos la!")[0].strip()
# remove o enunciado copiado da empresa: só o texto do próprio Felipe interessa
estagio = re.sub(r"Crie uma página.*?anteriormente\.\s*", "", estagio, flags=re.S)
exemplos.append({"instrucao": "Apresente-se e conte como você resolveu o teste técnico do estágio na EnterScience.", "resposta": estagio, "fonte": "github:TreinamentoEst-gio-de-Dev-ES"})

# ----------------------------------------------------------------------------
# 3. Grava
# ----------------------------------------------------------------------------
vistos, finais = set(), []
for ex in exemplos:
    chave = ex["resposta"][:120]
    if chave in vistos:
        continue
    vistos.add(chave)
    finais.append(ex)

with open(SAIDA / "estilo_felipe.jsonl", "w", encoding="utf-8") as f:
    for ex in finais:
        f.write(json.dumps(ex, ensure_ascii=False) + "\n")

from collections import Counter
print(len(finais), "exemplos")
print(Counter(e["fonte"].split(":")[0] for e in finais))
print("caracteres de resposta:", sum(len(e["resposta"]) for e in finais))
