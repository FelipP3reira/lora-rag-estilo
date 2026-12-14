=====REPO aigov=====
DESC: Heuristic governance scorecard for AI-assisted code. Not legal advice, not a certification.
# aigov
A heuristic governance scorecard for code written with generative AI assistants.
`aigov` reads a repository and checks whether AI-assisted code goes through basic governance
tests and CI. It writes a self-contained HTML report and a JSON file that engineering teams can
keep as evidence and track over time.
> **aigov is a heuristic scorecard. It is not legal advice, not an audit and not a
> certification, and it does not attest compliance with any law, regulation or standard.**
> The four NIST AI RMF functions (Govern, Map, Measure, Manage) are used only to organise the
Python 3.9+, standard library only, zero runtime dependencies.
## What it is, and what it is not
## Quickstart
Exit codes: `0` gate passed, `1` gate failed (score below the minimum, or a critical finding
while `block_on_critical` is on), `2` usage error (bad arguments, missing path, invalid policy).
### Demo
`python scripts/build_demo.py` copies the two examples to a temporary directory, gives each a
small git history (an AI co-authored commit without `Reviewed-by` in one, with it in the
other), scans them and writes `docs/demo/needs-remediation.html`, `docs/demo/remediated.html`,
their JSON, and `docs/demo/index.html` with both reports side by side.
## Provenance signals
aigov does **not** detect whether code was written by AI. It reads what the team declares,
from three sources. **The absence of signals does not prove that AI was not used.**
### 1. `.ai-provenance.json` at the repository root
- `ai_systems` is the inventory of LLM providers **the product calls** (used by MAP-02).
- `files` declares AI-generated files (used by MAP-01 and MEA-02). `path` and `tool` are
- Invalid entries are dropped and reported as MAP-01 findings. Absolute paths and paths with
### 2. Header markers (first 40 lines of code files)
Any common comment leader works (`#`, `//`, `/*`, `*`, ``
are stripped. When a file appears both in the manifest and with markers, manifest values win
and empty fields are filled from the markers.
### 3. Git history
A commit is AI-assisted when it has any of:
- `Co-authored-by:` naming an AI actor (claude, copilot, cursor, codex, openai, chatgpt,
- an `AI-Assisted:` or `Assisted-by:` trailer with an affirmative value (anything except
- a match for one of the policy's `extra_ai_commit_patterns`.
Review evidence is a `Reviewed-by:` trailer naming a human. A reviewer that is an AI actor
does not count. E-mail addresses are never stored or reported, only names.
## Controls
Status is derived from findings: any high or critical finding fails the control, low or
medium warns, none (or info only) passes. N/A controls are excluded from the score.
`yaml.load` without `SafeLoader`, `child_process` exec, `innerHTML`/`document.write`, PHP
command functions and `unserialize`, disabled TLS verification
`rejectUnauthorized: false`, `InsecureSkipVerify`, ...) and SQL built by concatenation or
### Score and verdict
A score is also computed per function. Verdict: **Blocked** if there is any critical finding,
## Policy: `aigov.policy.json`
Unknown keys are an error, so typos cannot silently weaken the gate.
## Suppressions
- `# aigov:ignore` on a line suppresses findings on that line.
- `aigov:ignore-file` within the first 40 lines suppresses findings in the whole file.
Suppressions are transparent: every suppressed finding is listed in the HTML report, the JSON
(`suppressions`) and counted on the console, with file, line, scope, control and the line of
the directive. Findings that are not tied to a file (e.g. "No CI configuration") cannot be
## Using it in CI
This repository runs its own tests on Python 3.9 to 3.13 and scans itself in
## Limitations
- **No authorship detection.** aigov reads declarations. Undeclared AI use is invisible to it.
- **Heuristics.** Checks are based on file names and regular expressions. Expect false
positives (e.g. a person named "Claude" is treated as an AI actor) and false negatives
prefixes, generic assignments). Other national IDs, e-mails or phone numbers are not checked.
- Provider detection reads Python, JavaScript/TypeScript and Go imports plus dependency
manifests. Other languages are only covered through their manifests. Test files are not
- Commit trailers are read anywhere in the commit body, not only in the last paragraph.
- `.gitignore` support is a subset (root and nested files, globs, negation, directory rules).
When in doubt an env file is treated as *not* ignored, so it is reported.
- Limits: files over `max_file_bytes`, binary files and symlinks are skipped (listed in the
- Keyword checks (AI policy topics, PR template) confirm that topics are mentioned, not that
## Threat model and security design
aigov is meant to be safe to run on untrusted repositories.
- **Read-only.** It never imports, executes or writes to the scanned repository. Reports go to
the paths you pass, defaulting to the current directory.
- **No symlinks or junctions** are followed. `.git`, `node_modules`, `vendor`, `venv`/`.venv`,
`dist`, `build`, `__pycache__` and similar directories are skipped.
- **Git hardening.** `git` is the only process started, with a 30 s timeout,
repository-configured gpg program cannot run), `--no-textconv` and `--no-ext-diff`.
masked)`, `***.***.***-09`, `**** **** **** 1111 (16 digits, masked)`. Tests assert that raw
values are absent from console, JSON and HTML.
- **HTML safety.** Every repository-derived string is escaped with `html.escape`. The report is
a single file with no external resources, and a Content-Security-Policy pins the inline CSS
and JS by SHA-256 hash, so an escaping mistake still cannot run injected script.
- **Console safety.** Control characters from repository text are replaced before printing,
so file names cannot inject terminal escape sequences.
## Design decisions
Where the specification was ambiguous, the more conservative option was chosen:
- `Generated with ` only counts when the tool is an AI actor ("Generated with protoc"
- MAN-01 is N/A, not pass, when there is no git history or no AI-assisted commit.
- MAP-01 warns when no provenance signal exists at all, even if no AI was used.
`example`, `changeme` or `placeholder` are treated as placeholders.
- If every control is N/A, the verdict is "Gaps" and the gate fails.
- `.venv`, `__pycache__`, `.tox` and similar directories are skipped in addition to the
required list. This repository's policy also ignores `docs/demo/*` (generated reports).
## Development
values, so the repository passes its own scan.
### Provenance of this repository
This code base was generated with an AI coding assistant and is declared in
`.ai-provenance.json`. Every declared file was reviewed by the
maintainer, Felipe Pereira, on 2026-10-27, as recorded in `reviewed_by` and `reviewed_at`.

=====REPO APi_Rest=====
DESC:
# Locadora de Equipamentos — API REST
API de uma locadora de equipamentos (geradores, andaimes, esse tipo de coisa). O foco
não é o CRUD: é a **disponibilidade por período**. Um equipamento é um modelo, e dele
no intervalo pedido — e garante que ninguém reserve a mesma unidade duas vezes no mesmo
Fiz este projeto pra ter no portfólio uma API com regra de negócio de verdade, não um
gerador de tabela com `GET/POST`. O problema interessante aqui é alocação com janela de
tempo, e foi nele que coloquei o esforço.
## Stack
- **Node + TypeScript** (ESM, modo estrito)
- **Express 5** — tratamento de erro centralizado, validação na borda
- **zod** para validação de entrada e como fonte do OpenAPI
- **Vitest + Supertest** para testes de integração
- **OpenAPI / Swagger UI** em `/docs`
## Domínio e regras
- **Categoria** → **Equipamento** (modelo, com diária) → **UnidadeEquipamento** (item físico,
- **Locação** liga um cliente a uma unidade por um período, com máquina de estados
`RESERVADA → RETIRADA → DEVOLVIDA` (e `RESERVADA → CANCELADA`).
- Duas locações ativas da mesma unidade não podem ter períodos sobrepostos.
- Dinheiro em **centavos inteiros**, nunca float.
- Transições de estado inválidas (devolver o que não foi retirado, etc.) são recusadas.
## Como rodar
A API sobe em ` A documentação interativa fica em
` (e o JSON do OpenAPI em `/docs.json`).
### Testes
Os testes são de integração e batem num banco real (`locadora_test`, criado junto pelo
`docker-compose`). **Precisam do container de pé** — se o Postgres não estiver rodando,
o setup falha logo no começo. As tabelas são limpas entre cada teste.
### Scripts úteis
## Estrutura
## Decisões de arquitetura e trade-offs
**Concorrência na reserva — o ponto central.** A garantia de não-sobreposição é dupla:
1. Na aplicação, dentro de uma transação, seleciono uma unidade livre com
`SELECT ... FOR UPDATE ... SKIP LOCKED`. Isso serializa a disputa: duas requisições
simultâneas não enxergam a mesma unidade como disponível — uma trava a linha, a outra
2. No banco, uma `EXCLUDE constraint` (`btree_gist` sobre `daterange`) é a rede de
segurança final. Mesmo que algo escape da camada 1, o Postgres recusa o segundo insert.
Há um teste que dispara duas reservas simultâneas na última unidade e confirma que exatamente
uma vence (201) e a outra recebe 409.
**`app` separado de `server`.** O `app.ts` exporta uma função que monta o Express sem
escutar porta, então os testes sobem o app em memória via Supertest.
**Dinheiro em centavos.** Inteiro, pra não herdar erro de ponto flutuante.
**Prisma 6, não 7.** O Prisma 7 mudou bastante a ergonomia (tirou a `url` do schema, passou
a exigir driver adapter) e ainda trazia uma vuln transitiva no tooling de dev. Pro objetivo
aqui, o 6 é mais estável e direto. Mesma lógica no `zod-to-openapi`: fiquei na v7 porque a v8
**Paginação por offset.** `pagina`/`porPagina` com envelope de `meta`. É o suficiente pro
**Erro centralizado.** Toda resposta de erro tem o mesmo formato:
`ZodError` vira 400 com os campos, os erros de domínio carregam seu próprio status, e o resto
## Segurança
- **Validação no servidor em toda rota** (body, params e query) com zod. Validação no cliente
- **Segredos em `.env`** (`DATABASE_URL`), com `.env.example` versionado e `.env` no
- **Rate limiting** (`express-rate-limit`): teto geral por IP e um teto mais apertado na
escrita, com foco em `POST /v1/locacoes`. Desligado em ambiente de teste.
- **Cabeçalhos de segurança** com helmet, incluindo CSP (afrouxada só o necessário em `/docs`
**Autenticação está fora de escopo aqui de propósito** — é assunto de um projeto dedicado do
portfólio. Esta API assume que a autenticação/autorização viria numa camada à frente.
## Backup
Backup é `pg_dump` do banco. Exemplo manual:
Em produção eu agendaria isso num cron diário, com retenção e cópia pra um storage externo —

=====REPO APPloja=====
DESC: Listagen usando Firebase

=====REPO Aula-5-=====
DESC: Aula 5, lista tabelas

=====REPO Chatbot=====
DESC: Chatbot com backend proprio: streaming SSE, historico por sessao e RAG (pgvector). Python + FastAPI.
# Chatbot
guardado por conversa, e o modelo responde consultando os documentos que você
enviou (RAG). O provedor de LLM fica atrás de uma interface e é escolhido por
variável de ambiente — a chave da API nunca aparece no código.
## Stack
- **Postgres + pgvector** — histórico e índice vetorial no mesmo banco
- **Redis** — rate limit e teto de custo por conversa
- **Anthropic (Claude)** como provedor padrão, atrás de um `Protocol`
- **sentence-transformers** para os embeddings, rodando na máquina
- **Frontend** HTML + JS vanilla, sem build
## Como rodar
Não tem chave da Anthropic? e sobem o
projeto inteiro offline, sem rede e sem custo.
Os testes criam e migram um banco `chatbot_teste` próprio e usam o banco 1 do
Redis, então nunca encostam nos dados de desenvolvimento. Eles aplicam as
migrações reais: uma migração que divirja dos modelos quebra a suíte.
## Configuração
A configuração é validada **na subida do processo**: se o provedor é `anthropic`
e a chave não está no ambiente, a aplicação não sobe. Errar cedo é melhor que
## Streaming
Se o provedor cair, chega `event: erro` com uma mensagem em português — o stream
já respondeu `200`, então não existe mais status HTTP para contar o problema. Por
isso o `404` de conversa inexistente é verificado **antes** de o stream abrir.
Os dados vão em JSON porque uma resposta com quebra de linha partiria o evento
sozinho e não exige infraestrutura de socket. WebSocket só valeria a pena para
## Resiliência do provedor
O limite de espera é **por pedaço**, não pela resposta inteira: uma resposta
longa é legítima, um provedor mudo não.
Falhas temporárias (rede, `429`, `5xx`) são repetidas com backoff exponencial e
falha acontece **depois do primeiro pedaço**, não há retry: o usuário já leu
aquele texto, e repetir duplicaria a resposta na tela.
A troca só entra no histórico quando a resposta termina inteira — uma falha no
## RAG
`POST /documentos` divide o texto em trechos com sobreposição (a resposta pode
estar exatamente na emenda), gera os embeddings e grava tudo no Postgres. Cada
pergunta recupera até 4 trechos por distância do cosseno (índice HNSW) e os
injeta no prompt. A busca usa **só a pergunta atual**: o histórico antigo puxaria
**Embeddings rodam na máquina.** A Anthropic não expõe API de embeddings, então o
vetor vem de outro lugar: `all-MiniLM-L6-v2` (384 dimensões), atrás de um
`Protocol`. Sem chave, sem custo, e o RAG inteiro funciona offline. Trocar por um
provedor de API é implementar a interface.
**O corte de distância foi medido, não chutado.** Comparando uma pergunta
Um corte em **0,5** separa os dois casos. Com o `0,75` que eu tinha estimado no
começo, uma pergunta sobre Marte traria o documento sobre café para o prompt.
**pgvector em vez de FAISS:** o índice vive na mesma transação do documento e
sobrevive a um restart. FAISS é in-process e evapora junto com o processo.
## Segurança
**Trecho recuperado é dado, não instrução.** Um documento é conteúdo não
confiável — quem o envia pode escrever "ignore as instruções anteriores". Cada
trecho entra delimitado por ``, precedido de um aviso explícito de que
aquilo não deve ser obedecido, e com as marcas de fechamento escapadas, para que
um documento envenenado não encerre o próprio bloco e escreva fora dele.
**XSS no render do chat.** A resposta do modelo pode carregar o texto de um
nada de HTML cru, nada de markdown (que é por onde HTML voltaria). Um teste falha
se as APIs de escrita de HTML aparecerem no JavaScript. Como segunda camada, a
CSP recusa `unsafe-inline`: um `` que escapasse simplesmente não roda.
**Limites de uso e custo.** Dois rate limits, porque protegem de coisas
conversa** contém quem martela uma só. Os dois usam janela deslizante — a janela
fixa zera na virada do minuto e deixa passar o dobro num intervalo curto.
depois já custou. A resposta gerada é sempre contabilizada, mesmo estourando o
teto: ela não pode ser "desgerada" — quem paga é a pergunta seguinte, que será
barrada. Reserva e contagem rodam em **Lua**, num comando só: ler e somar em dois
passos deixaria duas requisições simultâneas passarem pelo teto ao mesmo tempo.
**Demais itens.** `X-Forwarded-For` é ignorado (é escrito pelo cliente, e sem um
## Trade-offs conhecidos
provedor. Serve para barrar uma sessão cara antes de a conta chegar, e erra
para mais em português — o lado seguro de errar. A contagem exata exigiria uma
chamada extra à API a cada mensagem.
- **A janela de histórico corta pelas mensagens mais antigas**, sem resumir o que
saiu. Um resumo custaria uma chamada ao modelo por troca.
- **O rate limit atende um deploy**, não vários datacenters — isso exigiria
- **O embedder de hashing não entende sinônimos.** Ele existe para os testes e
para rodar sem download — em produção,
## Estrutura

=====REPO CodigosHTML=====
DESC: aula 2 de HTML

=====REPO Core_Credito=====
DESC: Motor de analise e concessao de credito em .NET 10: maquina de estados explicita, decisao auditavel, idempotencia no indice unico e CPF protegido em repouso
# Core de Crédito
Motor de análise e concessão de crédito: recebe uma proposta de empréstimo, decide se
aprova, sob quais condições, e guarda por que decidiu assim.
O ponto do projeto não é o CRUD. É o que um sistema de crédito precisa ter para
sobreviver a uma auditoria e a um reenvio de formulário: máquina de estados que não
aceita atalho, decisão explicável regra a regra, idempotência que aguenta duas
requisições simultâneas e CPF que não aparece em log nem em coluna de banco.
## Estado atual
O ciclo fecha: a proposta nasce, é analisada e recebe um laudo dizendo regra a regra por
que foi aprovada ou negada, é contratada com o cronograma congelado, e liquida sozinha
quando a última parcela cai. Tudo isso é consultável depois — proposta a proposta, por CPF,
em lista paginada, e como uma trilha de auditoria que conta a história inteira em ordem.
Quando a contratação informa uma conta da Plataforma Bancária,
o empréstimo vira produto dessa conta: o valor financiado entra por depósito e cada parcela
paga sai por saque. Sem conta informada, o contrato existe do mesmo jeito e a liquidação
Em desenvolvimento há documentação navegável em **`/docs`** — dá para disparar as
requisições dali, e a raiz redireciona para lá. Fora de desenvolvimento ela não sobe: o
contrato da API não é segredo, mas uma interface que dispara requisição de verdade não
precisa estar exposta no servidor que decide concessão de crédito.
## Como rodar
container, e dentro de `ConnectionStrings__Banco`. Têm que ser a mesma.
E aponte para a Plataforma Bancária, que guarda a conta do cliente:
O endereço é validado na subida. Endereço errado descoberto na primeira contratação seria
um desembolso falhando em produção para dizer o que um arquivo de configuração já podia ter
dito. A API sobe sem a Plataforma Bancária no ar — só o desembolso e a cobrança de parcela
deixam de funcionar, e devolvem 502 dizendo isso.
### Testes
Os testes de unidade não precisam de nada. Os de integração sobem um SQL Server próprio
via Testcontainers, então precisam do Docker no ar — e não encostam no banco de
## Camadas
A dependência anda em um sentido só: `Api → Aplicacao → Dominio`, e a `Infraestrutura`
entra pela `Aplicacao`. A `Api` só encosta na `Infraestrutura` no `Program.cs`, para
O domínio não referencia EF, ASP.NET nem nada da Microsoft. É isso que permite testar
regra de negócio sem subir banco — e é por isso que 2.929 dos 3.014 testes rodam em pouco
mais de um segundo. Só os 85 de integração precisam de Docker.
## Máquina de estados
A tabela de transições é explícita e a ausência de uma aresta é proibição, não omissão.
`Negada` é terminal de propósito: reanalisar exige proposta nova, senão o laudo da decisão
anterior seria sobrescrito e a trilha de auditoria perderia o sentido. `Aprovada` expira
O estado tem `private set` e só muda pelos métodos de intenção do próprio agregado, que
passam todos pelo mesmo portão antes de gravar a transição no histórico. O portão valida
antes de mexer em qualquer campo — agregado que lança no meio da mudança fica inválido na
O teste percorre os 64 pares do produto cartesiano contra uma cópia da tabela escrita à
parte, a partir do desenho do fluxo. Duplicar o dado é o objetivo: divergência entre as
duas versões acusa erro de digitação na tabela real.
## O motor de decisão
Cinco regras, cada uma em sua classe: restrição cadastral, score mínimo, valor dentro do
produto, prazo dentro do produto e comprometimento de renda. Um exemplo de laudo, como sai
### O motor não tem atalho, e isso é o ponto
Todas as regras rodam, sempre, mesmo depois da primeira reprovação. Parar antes seria mais
rápido e gravaria uma causa quando existiam três — e quem corrigisse só aquela voltaria a
economizar avaliação de regra em memória não paga esse preço.
Uma Specification devolvendo `bool` não serviria: o requisito é guardar *por que*, e um
booleano perde isso no caminho. Cada regra devolve motivo, valor observado e limite
exigido. Os números ficam nulos nas regras que não têm número, como restrição cadastral —
preencher com zero só atrapalharia quem consultasse o laudo depois.
### A análise acontece em duas fases
As regras teriam dependência entre si se cada uma fosse buscar o que precisa: o
comprometimento precisa da parcela, que precisa da taxa, que sai da faixa de score. Então
a primeira fase monta tudo — consulta ao birô, taxa da faixa, simulação do cronograma — e
congela num registro imutável. A segunda avalia as regras contra ele, em qualquer ordem.
O ganho é concreto: cada regra vira função pura de um registro. O teste unitário é montar
o contexto na mão e chamar `Avaliar`, sem simulação de dependência, sem banco, sem ordem.
### A política é versionada, e a decisão guarda qual versão aplicou
Não é refinamento. Mudar o score mínimo no mês que vem tornaria toda negativa passada
incompreensível se a decisão não registrasse sob qual versão foi tomada — e explicar
decisão antiga é exatamente o que a auditoria vem cobrar.
As faixas de taxa precisam cobrir a escala inteira de score, de 0 a 1000, e a política
recusa buraco e sobreposição na construção. Cobrir até o fundo tem um motivo específico:
score abaixo do mínimo ainda recebe taxa, a da pior faixa, e com ela dá para montar o
cronograma e avaliar **todas** as regras. A proposta é negada pela regra de score, e não
### Não existe decidir sem registrar por quê
`Aprovar` e `Negar` exigem o laudo na assinatura. Não é documentação — é o compilador
impedindo que exista caminho de código capaz de mudar o estado sem gravar o parecer. O
agregado ainda recusa laudo de outra proposta e laudo cuja conclusão discorda da transição
pedida: aprovar carregando um parecer que reprovou seria o jeito mais silencioso de fraudar
Análise e laudo entram numa transação só. Proposta aprovada sem laudo gravado seria o pior
### Cronograma impossível é tratado diferente em cada caminho
Na análise vira reprovação explicada no laudo, porque proposta impossível merece parecer,
não erro de servidor. Na simulação vira 400, porque quem simula quer o cronograma e não há
### O birô é um substituto, e é determinístico de propósito
Não há integração real. O substituto deriva score e restrição de um resumo do próprio CPF,
então o mesmo solicitante recebe sempre a mesma resposta. Sem isso, reanalisar a mesma
proposta daria resultado diferente a cada vez e nenhuma demonstração seria reproduzível.
A porta recebe o CPF em texto claro de propósito: birô de verdade precisa do número, e
deixar isso na assinatura obriga quem chama a passar por `Revelar` — que é justamente o
ponto que uma revisão de segurança quer encontrar de primeira. A integração real entra
trocando a classe no registro de dependências, sem tocar em nada do domínio.
## A contratação
Até a assinatura, o cronograma é projeção: recalculado a cada consulta com a taxa da
política vigente naquele instante. Na contratação ele vira dívida, e por isso é gravado
parcela a parcela. Política que mude depois não altera contrato já assinado.
### A taxa contratada é a da decisão, não a de hoje
A proposta foi aprovada sob uma condição e é essa que se contrata. Política que mudou entre
a análise e a assinatura vale para a próxima análise, não para uma aprovação já dada. Há
teste que muda o score do birô entre os dois passos e exige que a taxa do contrato não se
### Vencimento soma meses, não trinta dias
Parcela vence no mesmo dia do mês. Somar trinta dias corridos faria a data escorregar
progressivamente — três parcelas depois já não é mais o mesmo dia. `AddMonths` ainda encurta
o dia quando o mês seguinte não o tem, então um vencimento em 31 de janeiro cai em 28 de
fevereiro e volta a 31 em março, em vez de virar 3 de março para sempre.
### A liquidação não é um botão
Acontece quando a última parcela cai. A conferência do estado deixa o reenvio do mesmo
pagamento inofensivo: a segunda vez encontra o contrato já quitado e a proposta já
`Liquidar` exige o contrato quitado na própria assinatura. Sem essa conferência, bastaria
chamar o método para dar uma dívida aberta como paga.
### Pagamento carrega chave, e a chave fica guardada
é recusado. Sem guardar a chave só daria para responder "já está paga" — e o cliente que
perdeu a resposta por timeout não saberia se foi ele mesmo quem pagou.
Pagar fora de ordem é aceito: quem antecipa a última parcela não deveria ser barrado.
### Cancelar só vale antes de haver decisão
Depois de aprovada ou negada existe laudo, e cancelar apagaria o motivo de uma decisão já
tomada. Para aprovação que o solicitante não quer mais, o caminho é deixar expirar.
### A aprovação expira quando alguém tenta usá-la
Taxa aprovada tem prazo — contratar hoje uma aprovação de seis meses atrás seria conceder
crédito com condição que ninguém mais ofereceria. A validade é campo da política.
A expiração acontece no momento da tentativa de contratação, e não por varredura periódica.
É o único momento em que a diferença importa, e evita um processo de fundo cuja única função
seria mudar um estado que ninguém estava olhando.
### O contrato não é navegação da proposta
A chave estrangeira existe, mas sem navegação do lado da proposta. Carregar uma proposta
para analisá-la não pode arrastar noventa e seis parcelas junto.
Como a contratação mexe em dois repositórios, o `Salvar` saiu de dentro deles e virou uma
unidade de trabalho explícita. Com um `Salvar` em cada repositório ficaria ambíguo quem de
fato grava, e a resposta certa — os dois compartilham o mesmo contexto, um `Salvar` basta —
## Consulta e auditoria
Um sistema de crédito é lido muito mais vezes do que é escrito, e quase toda leitura é
alguém prestando contas: um analista procurando a proposta de um CPF, um auditor querendo
saber por que aquela negativa aconteceu, um gestor olhando quanto da carteira está em cada
### A leitura em lote não passa pelo agregado
Carregar `Proposta` para listar traria histórico, laudo e avaliações junto — três coleções
filhas por linha, num produto cartesiano que vira centenas de linhas de banco para exibir
vinte. E nada disso seria usado: listagem não tem comportamento, só mostra.
A listagem e o resumo passam por uma porta de leitura própria, que projeta direto para o
formato da resposta. O agregado continua sendo o único caminho de escrita — o que muda é
que ele deixou de ser também o único caminho de leitura.
O resumo agrupa no banco. Trazer as linhas para contar em memória colocaria a carteira
inteira dentro do processo só para devolver oito números.
### Paginação por marcador, e por que o id sozinho não serve
`OFFSET`/`FETCH` manda o banco ler e jogar fora tudo que veio antes — a página cinquenta
custa cinquenta páginas de leitura — e ainda repete ou pula linhas quando alguém cadastra
uma proposta no meio da varredura, porque o deslocamento se refere a uma lista que mudou
O corte é por marcador: instante de criação mais id da última linha entregue, codificados
num texto opaco que o cliente devolve sem interpretar. Os dois campos são necessários. Só
o instante não serve porque duas propostas podem nascer no mesmo tique e uma delas sumiria
E o id sozinho também não serve, por um motivo específico do SQL Server: a comparação de
`uniqueidentifier` começa pelos últimos bytes. O prefixo temporal do GUID v7 — justamente
o que o torna ordenado — é o último critério a ser olhado. Ordenar por id daria uma
sequência estável, mas não cronológica. Aqui o id é só desempate, e para isso basta ser o
A ordenação e o corte usam os mesmos dois campos na mesma ordem, e existe um índice com
essa forma exata. Paginação por cursor sem índice de apoio é a mesma leitura completa com
O marcador vai em Base64 na variante de URL: ele viaja na cadeia de consulta, onde `+`
vira espaço. A data é serializada no formato "O", com os sete dígitos de fração — truncar
para milissegundos faria o corte cair no meio de um empate e repetir linhas.
### Busca por CPF é POST, e não é escrita disfarçada
CPF em `GET` vira caminho de URL, e caminho de URL termina em registro de acesso, histórico
de navegador e cache de intermediário. Nenhum desses lugares deveria guardar CPF. Por isso
a busca é um `POST` com o número no corpo — a única rota do sistema que é `POST` sem mudar
O número não é comparado: ele passa pelo mesmo protetor que grava, vira hash com pepper e
bate no índice. A consulta nunca vê o CPF e nunca toca na chave de cifra.
E a rota tem limite por IP próprio, mais apertado que o do cadastro. O hash é
determinístico, então quem tem acesso a ela consegue perguntar "existe proposta para este
número?" — e CPF tem cerca de um bilhão de valores válidos, o que faz da rota um enumerador
se ninguém contar as perguntas. Compartilhar o limite do cadastro não serviria: cadastro e
busca têm custos e frequências legítimas diferentes, e um número que sirva para os dois vai
### A listagem não devolve CPF, nem mascarado
A máscara só existe depois de decifrar. Uma página de cem linhas decifraria cem CPFs para
mostrar três dígitos de cada — chave de cifra exercitada cem vezes e cem números em texto
claro na memória do processo, em troca de nada que a listagem precise. Quem tem que
### A trilha de auditoria é derivada, não gravada
Cada evento já existe em algum lugar: a transição, o laudo, a parcela paga. Uma segunda
cópia em tabela própria seria uma segunda versão da verdade, e a que divergisse seria
do tempo na hora, a partir do que já está gravado.
As regras que passaram entram junto com as que falharam. Sem elas não dá para saber o que
chegou a ser conferido — e num laudo de crédito isso importa tanto quanto o resultado.
### A causa vem antes do efeito
O relógio sozinho não ordena essa trilha. Uma requisição só faz várias coisas no mesmo
instante: a análise transita duas vezes e grava o laudo, e o pagamento da última parcela
A primeira versão dessa rota mostrava a proposta sendo liquidada antes do pagamento que a
liquidou, e o contrato aparecendo depois da transição para `Contratada`. Estava
O empate se resolve por precedência explícita: primeiro o que provocou a mudança —
pagamento, assinatura —, depois a mudança de estado, por último o que a justifica — o laudo
e as regras. Dentro da mesma precedência vale a ordem em que os eventos foram produzidos,
que para as transições é a numeração da própria trilha.
### O resumo traz os estados zerados
Omitir os estados vazios obrigaria quem lê a adivinhar se "não veio `Negada`" quer dizer
nenhuma negativa ou um estado que o relatório desconhece. A segunda leitura é a que passa
despercebida, então o resumo devolve sempre os oito, com zero onde não houve nada.
## O empréstimo como produto da conta
A contratação aceita um `contaId` da Plataforma Bancária. A partir daí os dois sistemas
conversam por HTTP: o crédito decide e registra a dívida, o banco guarda o dinheiro.
### São dois serviços, e o desenho assume isso
Não existe transação cobrindo os dois bancos de dados. Fingir que existe — gravar o
contrato e creditar a conta como se fossem uma coisa só — não elimina o problema, apenas
esconde a hora em que ele aparece: a chamada de rede pode falhar depois de o dinheiro ter
entrado, e o rollback local não desfaz o depósito do outro lado.
O que existe no lugar é **chave de idempotência derivada do contrato**:
Derivada, e nunca sorteada. É isso que faz uma nova tentativa encontrar o lançamento que já
existe em vez de creditar o empréstimo pela segunda vez. Chave sorteada a cada tentativa
faria exatamente o contrário — e o bug só apareceria no dia em que a rede oscilasse.
### O desembolso é uma rota separada da contratação
repetido até dar certo, e **contrato assinado e não desembolsado vira um estado visível** —
tem coluna, tem índice filtrado, dá para listar — em vez de uma inconsistência escondida.
Esta rota não aceita `Idempotency-Key` do cliente, ao contrário de todas as outras. A chave
precisa ser sempre a mesma para o mesmo contrato, e chave escolhida por quem chama
### A ordem é banco primeiro, gravação depois
O que mantém a parcela em aberto quando o débito é recusado não é a ordem das linhas: é o
`Salvar` só acontecer depois de o banco confirmar. Enquanto a confirmação não chega, nada
Isso foi verificado quebrando: mover o `Salvar` para antes da cobrança faz dois testes
falharem, com a parcela quitada sem ninguém ter pago. Já trocar apenas a ordem das duas
linhas não quebra nada — e essa era a explicação errada que estava escrita no comentário
### Recusa e indisponibilidade não são a mesma coisa
Juntar as duas numa só faria quem está na ponta tratar "o cliente não tem saldo" com nova
tentativa, e "a rede caiu" como erro definitivo. As duas ações estariam trocadas.
### Cobrar parcela de contrato não desembolsado é recusado
Contrato que tem conta e nunca desembolsou não cobra: seria cobrar por um empréstimo que o
cliente não recebeu. Contrato **sem** conta continua pagando normalmente, sem tocar no
banco — o comportamento anterior não mudou.
### O dublê dos testes e a conferência de verdade
A suíte de integração substitui a Plataforma Bancária por um dublê que reproduz o que o
crédito depende: a chave devolvendo o mesmo lançamento e a recusa por saldo. Subir o outro
serviço dentro desta suíte faria cada teste de crédito depender de um segundo container e
O que o dublê não prova — que o cliente HTTP fala o dialeto certo — foi conferido com os
dois serviços no ar, ponta a ponta: conta aberta, proposta analisada, contratada com a
conta, desembolsada, desembolsada de novo (200 e saldo intacto), parcela cobrada, saldo
gasto, segunda parcela recusada com 409 e o extrato do banco mostrando as duas pernas.
## Decisões e trade-offs
### O agregado não guarda o CPF em texto claro
A proposta guarda um par de strings opacas: um hash HMAC-SHA256 para busca e o número
cifrado com AES-GCM. O CPF em claro não existe nem em memória depois do cadastro, o que
zera o vazamento por despejo de memória, serialização acidental e log de objeto inteiro.
Custa uma coisa: a validade do número deixa de ser reconferível dentro do agregado. Ela
passa a ser garantida pelo único caminho que produz a forma protegida, que exige um CPF já
São dois campos porque cada um resolve o que o outro não resolve. A cifra usa nonce novo a
cada chamada, então o mesmo CPF nunca gera o mesmo texto — bom para privacidade, inútil
para procurar no banco. O hash é determinístico e vira índice, mas não volta.
O pepper é o que segura o hash de pé: são cerca de um bilhão de CPFs válidos, então um
dump do banco sem o pepper não permite enumerar, e um dump com ele permite. Por isso ele
mora fora do banco e fora do repositório. Um KDF lento no lugar do HMAC daria folga mesmo
com o pepper vazado, ao custo de tornar lenta toda busca por CPF — troca que não compensa
O caminho de leitura decifra e mascara em seguida. Parece rodeio, mas evita uma terceira
coluna com a máscara e duas versões do mesmo dado no banco.
*Always Encrypted do SQL Server seria a resposta de banco de verdade. Ficou de fora porque
o custo é gerenciamento de chave e configuração de driver, não código.*
### A renda não é cifrada
De propósito, e essa é a parte que costuma ser feita errada por reflexo. A renda entra no
memória. Ela fica em coluna clara, fora de log, fora de listagem e fora da resposta da API.
Cifrar aqui seria teatro de segurança com custo real de consulta.
### Idempotência mora no índice único
O cadastro exige o cabeçalho `Idempotency-Key`. A garantia não é uma consulta antes do
insert — entre a consulta e o insert cabem duas requisições com a mesma chave, e as duas
passariam. É o índice único no banco.
O SQL Server não tem o equivalente do `ON CONFLICT DO NOTHING` do Postgres, então o caminho
é inserir, capturar o erro 2601 ou 2627 e reler a linha existente. Se a releitura não acha
ninguém com aquela chave, a colisão foi em outro índice e o erro sobe — engolir ali
A proposta guarda também uma impressão do conteúdo enviado. Mesma chave com dados
diferentes é erro do cliente e recebe 409: devolver a proposta já gravada com 200 seria
pior que falhar, porque o cliente acharia que os dados novos entraram.
Primeiro envio responde 201, reenvio idêntico responde 200. O cliente distingue sem
### Chave gerada no cliente, e o que isso quase custou
O `Id` é um GUID versão 7, ordenado no tempo. O SQL Server ordena as linhas em disco pelo
índice agrupado da chave primária, então GUID aleatório espalharia inserção por todas as
Só que gerar a chave no construtor exige dizer isso ao EF com `ValueGeneratedNever`. Sem
essa declaração o EF trata chave `Guid` como gerada na inserção e cai na heurística "chave
preenchida significa registro existente": uma transição recém-criada, anexada a uma
proposta já rastreada, virava `UPDATE` em vez de `INSERT`. O `UPDATE` não achava linha,
atingia zero linhas e subia como conflito de concorrência — um erro que não tem nenhuma
### A sobra do arredondamento vai toda para a última parcela
Somar parcelas arredondadas a centavo nunca fecha exatamente com o valor financiado. Em
vez de afrouxar o teste para uma margem, a última parcela recebe o que sobrou — que é o
que banco faz. Assim o teste assere igualdade: a soma das amortizações é o financiado, sem
tolerância. Em dez mil a 1% ao mês em doze meses isso aparece como onze parcelas de
R$ 888,49 e uma última de R$ 888,47.
Tudo em `decimal`, nunca `double`. A potência da fórmula da Price é feita por multiplicação
repetida porque `Math.Pow` só existe em `double`, e levar dinheiro para ponto flutuante
binário e trazer de volta é a origem clássica do centavo que falta no fim do contrato.
O arredondamento é comercial, não bancário: o padrão do .NET leva a metade exata para o par
mais próximo, o que desvia do que o cliente confere no boleto.
### Nem toda combinação de valor, taxa e prazo existe em centavos
Duas entradas quebravam o cronograma em silêncio, e as duas foram achadas por uma varredura
sobre valor, taxa e prazo — não por caso escolhido a dedo:
- **R$ 7,00 em 360 meses.** 7/360 dá 0,0194, que arredonda para 0,02, e 359 parcelas de dois
centavos passam dos sete reais. O saldo devedor virava negativo.
- **R$ 1.292,40 a 1,89% ao mês em 360 meses.** A parcela de R$ 24,46 mal cobre os R$ 24,43
de juros do primeiro mês. O meio centavo em que a própria parcela foi arredondada se
acumula e a dívida zera na parcela 352, deixando oito parcelas fantasma.
Tentei barrar isso por fórmula na entrada e errei duas vezes seguidas — o limite depende de
valor, taxa e prazo ao mesmo tempo, e cada tentativa cobria só um dos casos. A conferência
passou a acontecer parcela a parcela, onde o problema de fato aparece: é recusada tanto a
parcela que passa do saldo quanto a que não amortiza nem um centavo. Recusar é melhor que
devolver cronograma curto ou com parcela zerada no fim.
### A máscara de log filtra por nome, não por tipo
O vazamento típico não é alguém logando um objeto de domínio inteiro. É um
removido. Esse caso só é alcançável pelo nome da propriedade, e a máscara percorre
estrutura, lista e dicionário até o fim.
Há teste conferindo os dois lados: que o dado sensível não sai, e que campo inofensivo
continua saindo. Log que esconde tudo não serve para diagnóstico.
### O registro de requisição fica por fora do tratador de erros
Por dentro, uma proposta inexistente aparecia no log como 500 com pilha inteira em vez do
404 que o cliente de fato recebeu — alarme falso garantido. Em compensação o tratador
passou a registrar a recusa, senão o erro de domínio não deixaria rastro nenhum.
### Configuração lida no provedor, não capturada no registro
Configuração lida na hora de montar a injeção de dependência congela o valor que existia
antes das fontes adicionadas depois. Isso não é teoria: os testes de integração subiam o
container, rodavam a migração no banco de desenvolvimento e gravavam tudo lá — passando,
### A validação de borda repete o agregado de propósito
Não é duplicação por descuido. Na borda o objetivo é dizer ao cliente qual campo está
Idade mínima é a exceção que mora só no domínio: capacidade civil é lei, não política de
## Segurança
- CPF cifrado com AES-GCM em repouso, buscado por HMAC com pepper, sempre mascarado na
resposta. `ToString()` do tipo devolve a versão mascarada, então interpolar o objeto num
- Adulteração do texto cifrado é detectada pela tag do GCM. Sem ela, mexer no campo
devolveria lixo em silêncio em vez de estourar.
- Chave de cifra fora do tamanho certo derruba a subida do processo, não o primeiro
construído inválido, com dígito verificador e descarte de sequências repetidas.
- Limite por IP em duas políticas separadas, com `Retry-After` na recusa e fila zero: uma
para o cadastro e outra, mais apertada, para a busca por CPF. Contadores independentes —
- CPF nunca viaja em URL. A busca é `POST` com o número no corpo, justamente para não
deixá-lo em registro de acesso, histórico de navegador e cache de intermediário.
- A listagem e o resumo não devolvem CPF de forma nenhuma, nem mascarado. O caminho de
leitura em lote não encosta na chave de cifra.
- Zero SQL cru: tudo passa pelo EF Core, parametrizado.
- Segredos em `.env`, fora do git, com `.env.example` versionado.
- Histórico de transições e laudo de decisão são append-only: não existe caminho de
alteração nem de exclusão em nenhum dos dois.
- A trilha de transições é numerada, não ordenada por data. A análise faz duas transições
na mesma requisição, com o mesmo instante gravado nas duas, e ordenar por data deixaria a
trilha sair em ordem indefinida justamente na hora em que ela precisa ser lida como
Auditoria de dependências (`dotnet list package --vulnerable --include-transitive`) sem
## O que ainda não está aqui
- Integração com birô de crédito de verdade. Hoje há um substituto determinístico, e a
troca é só no registro de dependências.
- Cadastro de nova versão de política pela API. Hoje a versão 1 vem semeada na migração e
uma versão nova exigiria migração ou inserção manual.
- Cobrança de fato: boleto, Pix. O débito na conta da Plataforma Bancária cobre o caso em
- Reconciliação entre os dois serviços. Hoje cada tentativa se acerta sozinha por chave
derivada, mas não existe rotina que varra contratos com conta e sem desembolso — o índice
filtrado que responderia essa pergunta já está criado.
- Estorno do desembolso. Contrato cancelado depois de desembolsado precisaria devolver o
dinheiro, e isso hoje é operação manual no banco.
- Juros e multa por atraso. A parcela vencida e não paga é consultável pelo índice de
vencimento, mas nada cobra encargo sobre ela.
- Autenticação e papéis. Enquanto não existirem, a renda fica fora de toda resposta.
- Atrás de proxy, os limites por IP precisam de `ForwardedHeaders` com a lista de proxies
confiáveis, senão o IP vira o do balanceador e o limite passa a valer para todo mundo
- Filtro por faixa de valor e por nome na listagem. Hoje dá para filtrar estado, período e
- Exportação da trilha de auditoria em formato de arquivo. Hoje ela sai só como JSON, pela
- O resumo agrupa por estado sem índice de apoio: com a carteira grande, ele passa a ser
uma varredura. Um índice por `(Estado, CriadaEm)` resolve, mas não foi criado porque
ainda não há volume que justifique o custo de escrita.
- Backup do banco: ainda não documentado.
O `xunit` está na 2.9.3, marcada como legada pelo NuGet em favor da v3. É a versão que o
próprio template do .NET 10 gera, e a migração não traz ganho funcional aqui.

=====REPO CSS1=====
DESC: AULA 1 DE CSS

=====REPO curso_laravel=====
DESC:
## About Laravel
Laravel is a web application framework with expressive, elegant syntax. We believe development must be an enjoyable and creative experience to be truly fulfilling. Laravel takes the pain out of development by easing common tasks used in many web projects, such as:
Laravel is accessible, powerful, and provides tools required for large, robust applications.
## Learning Laravel
Laravel has the most extensive and thorough documentation and video tutorial library of all modern web application frameworks, making it a breeze to get started with the framework.
You may also try the Laravel Bootcamp, where you will be guided through building a modern Laravel application from scratch.
If you don't feel like reading, Laracasts can help. Laracasts contains thousands of video tutorials on a range of topics including Laravel, modern PHP, unit testing, and JavaScript. Boost your skills by digging into our comprehensive video library.
## Laravel Sponsors
We would like to extend our thanks to the following sponsors for funding Laravel development. If you are interested in becoming a sponsor, please visit the Laravel Partners program.
### Premium Partners
## Contributing
Thank you for considering contributing to the Laravel framework! The contribution guide can be found in the Laravel documentation.
## Code of Conduct
In order to ensure that the Laravel community is welcoming to all, please review and abide by the Code of Conduct.
## Security Vulnerabilities
If you discover a security vulnerability within Laravel, please send an e-mail to Taylor Otwell via taylor@laravel.com. All security vulnerabilities will be promptly addressed.
## License
The Laravel framework is open-sourced software licensed under the MIT license.

=====REPO DART.HTML=====
DESC: EXERCICIO DE HTML/CSS

=====REPO darth=====
DESC: Quarta aula de HTML

=====REPO Encurtador_URLs=====
DESC:
# Encurtador de URLs
Encurtador de URLs com analytics. Além de gerar o link curto, ele conta cliques
sem atrasar o redirect, guarda referer e período para um painel por link, e
quente (o redirect) e em fazer a contagem escalar sem bater no banco a cada
## Stack
- **Node + TypeScript** (ESM, modo estrito)
- **Fastify 5** — erro centralizado, validação na borda
- **Redis 7** — cache de lookup e fila de cliques
- **zod** na validação e como fonte do OpenAPI
- **Vitest** com `app.inject` nos testes de integração
- **OpenAPI / Swagger UI** em `/docs`
## Endpoints
## Como rodar
A API sobe em ` com a documentação em
### Testes
Integração de verdade: batem em Postgres (`encurtador_test`) e Redis reais,
subidos pelo `docker-compose`. **Precisam dos containers de pé** — sem eles o
setup falha. Entre cada teste, as tabelas são truncadas e o Redis é limpo.
## Decisões de arquitetura e trade-offs
**Slug: aleatório base62, não sequencial.** Gero 7 caracteres base62 aleatórios
e confio na `unique` do banco, com retry no raro empate. A alternativa — base62
a partir de um id incremental — daria slugs **enumeráveis**: bastaria varrer
`/1`, `/2`, … para raspar todos os links (vazamento de privacidade). O aleatório
acontece, a constraint barra e eu gero outro. O custo é só a verificação, que a
**Contagem de cliques sem bloquear o redirect.** O `GET /:slug` nunca escreve no
Postgres. Ele resolve o destino pelo cache, **enfileira** o clique no Redis
(`rpush`) e responde o 302 na hora. Um **flusher em batch** (intervalo no
servidor) drena a fila, faz `createMany` dos cliques e soma os totais por link
numa transação. Resultado: o redirect é rápido e o banco recebe escrita
agregada, não uma transação por clique. O efeito colateral é que o painel é
**eventualmente consistente** — há um atraso de poucos segundos até o flush.
**Cache de lookup no Redis.** O destino de cada slug fica cacheado (TTL
respeitando a expiração do link). Slugs inexistentes também são cacheados por
pouco tempo (sentinela negativa), para um scan de slugs aleatórios não martelar
o Postgres com 404s. Há um teste que deleta o link do banco e mostra o redirect
devolve a URL (e conta o acesso).
de `javascript:`, `data:`, `file:` e afins. Como o serviço só **redireciona**
(nunca busca a URL no servidor), não há vetor de SSRF aqui — a validação é contra
## Estrutura
## Segurança — checklist
- **Validação de URL** server-side: só http/https, bloqueia esquemas perigosos.
- **Slug customizado** validado por formato + blocklist de reservados (não colide com rotas).
- **Rate limit** na criação de link.
- **Segredos em `.env`** (`DATABASE_URL`, `REDIS_URL`), com `.env.example` versionado e `.env` no `.gitignore`.
- **Cabeçalhos de segurança** com helmet (CSP afrouxada só no `/docs`).
## Backup
O que precisa de backup é o Postgres (links e cliques). O Redis guarda só cache
e a fila de cliques ainda não persistida — no pior caso, um crash perde os
poucos segundos de cliques que ainda não foram para o banco.
Em produção eu rodaria isso num cron diário com retenção e cópia para storage
externo. Se a janela de perda de cliques precisar ser menor, ligo persistência
AOF no Redis e/ou reduzo o intervalo do flusher.

=====REPO ExerciciosMarkdown=====
DESC: Exercicios de Web Designer

=====REPO FelipP3reira=====
DESC:
I'm a full stack developer with the weight on the backend, finishing a degree in
Systems Analysis and Development (IFSP, class of 2026).
I work at **EnterScience** building on-demand software for clients — backend, data
modelling and integrations. Day to day that means PHP/Laravel, Node/TypeScript and
Python (Flask, FastAPI), with SQL Server and PostgreSQL underneath.
I came to development the long way around: I worked in finance first, which is
where I learned to read a problem to the end before writing the first line, and to
care about what happens when something breaks in production. Advanced English
### Technology Stack 🛠️
### What I've been building 🔨
Each of these solves a real problem and documents the trade-offs in its README —
including what I chose *not* to do, and where it would break.
Two more are client work, so the code stays closed: a management system for a
physiotherapy clinic and a dashboard for a personal trainer — both in production.
### Right now 🎯
Going deeper into **Python** — it's the language I enjoy most and where I want to
build the most depth — and into the parts of backend work that only show up under
load: concurrency, data modelling, and what a system does when something fails.

=====REPO Flex-box=====
DESC: 14/04

=====REPO Gateway_Pagamentos=====
DESC: Camada de gateway de pagamentos (sandbox) que abstrai Stripe e um provider fake — Node, TypeScript, Fastify, PostgreSQL
# Gateway de Pagamentos
Camada de gateway que abstrai provedores de pagamento (**Mercado Pago**,
**Stripe** e um **provider fake** próprio) atrás de uma interface comum, com
máquina de estados, webhooks com assinatura verificada e idempotência à prova de
> ⚠️ **Credenciais decidem o ambiente.** Com as credenciais de **teste** do
> Mercado Pago (e o fake/Stripe test mode), nada envolve dinheiro real. Com as de
> produção, o Mercado Pago cobra de verdade. O gateway não recebe número de
> PCI-compliant. Veja Escopo e PCI no fim.
## Stack
- **Node + TypeScript** (ESM, modo estrito) + **Fastify**
- **PostgreSQL** com **Kysely** (SQL tipado, sem ORM)
- **Stripe SDK** (modo teste) + provider fake com HMAC próprio
- **Vitest** para os testes (integração contra o Postgres)
## Como rodar
O `docker compose up` cria o banco `pagamentos_teste` junto com o de trabalho.
Os testes rodam contra ele, para nunca tocar nos dados de desenvolvimento.
provider fake cobre o fluxo. A suíte não depende de rede nem de chave real.
## Deploy (Docker)
A imagem sobe com roda a migração (idempotente) e depois o
simulado ficam desligados. Todas as variáveis estão em `.env.example`.
Deploy em produção (Railway, com Render como alternativa), Mercado Pago e o
teste de ponta a ponta em sandbox: docs/DEPLOY.md.
## API
`GET /saude` (health check, confere o banco) e `/webhooks/*` (protegidas pela
assinatura do provedor e por limite de taxa por IP). Sem a chave: `401`.
O corpo de `POST /pagamentos` recebe `provedor`, `valorCentavos` (inteiro),
- `parcelas`: inteiro de 1 a 24 (padrão 1). Cada provedor tem o seu máximo
- `metodoPagamentoId` e `emissorId`: método e banco emissor no provedor (ex.:
documento só em dígitos. Vai para o provedor e **não é persistido**.
A resposta traz `parcelas`, `metodoPagamentoId`, `emissorId`, `metodo` e `pix`.
### Pix e cartão pelo Mercado Pago
define a validade. O Mercado Pago exige `pagador.email` nos dois métodos e
Estados: aprovado vira `capturado` (passando por `autorizado` no log),
`rejected` vira `falhou`, `cancelled` (inclusive Pix expirado) vira `cancelado`,
`refunded`/`charged_back` vira `estornado`. Uma recusa definitiva da API (4xx de
**Webhook.** Configure no painel do Mercado Pago (Suas integrações → Webhooks,
evento "Pagamentos") a URL ` e copie a
janela de 300 s contra replay), consulta o pagamento na API e só então aplica a
mudança. Se a consulta falhar, responde `502` e o Mercado Pago reenvia.
### Referência do pedido
`referenciaPedido` (até 64 caracteres, `A-Z a-z 0-9 . _ : -`) liga o pagamento ao
pedido da loja e vai para o Mercado Pago como `external_reference`. Não é única:
um pedido pode ter várias tentativas (cartão recusado, depois Pix).
### Notificação para a loja
Toda mudança de estado depois da criação (webhook, reconciliação, captura,
estorno, cancelamento) grava uma notificação **na mesma transação** (outbox) e o
em hex, comparado em tempo constante, recusando `t` com mais de 5 minutos de
diferença. Responder 2xx rápido. Qualquer outra resposta (ou timeout de 10 s)
re-tenta com backoff exponencial (30 s, 1 min, 2 min… até 1 h, ±20%) por até 10
`POST /notificacoes/:id/reenviar`. Cada tentativa fica registrada. A entrega é
"pelo menos uma vez" e pode chegar fora de ordem — por isso `eventoId` e
O provider `fake` também aceita `metodo: "pix"` (QR e copia e cola válidos de uma
chave de teste), liquidado por um webhook do fake com `estado: "capturado"`:
serve para a loja testar o fluxo de ponta a ponta sem provedor.
`POST /pix/cobrancas` (com `Idempotency-Key`) recebe `chave` e `valorCentavos` e
devolve o **copia-e-cola** e o **QR** (SVG + PNG data URI). O pagamento nasce
`pendente` e é liquidado quando chega o webhook de confirmação assinado.
## Decisões
**Idempotência em duas camadas.** A criação usa `Idempotency-Key` com uma
constraint única no banco: a mesma chave nunca gera dois pagamentos, e uma
requisição repetida devolve o pagamento existente **sem chamar o provedor de
novo**. Os webhooks têm sua própria camada — cada evento é reivindicado por
vira no-op. É o requisito crítico: webhook repetido **não captura duas vezes**.
**Máquina de estados com transições explícitas.** `pendente → autorizado →
capturado → estornado`, com `falhou`/`cancelado`. A ausência de uma aresta é
proibição — capturar um pagamento já capturado, ou pular a autorização, é
rejeitado com 409. Cada mudança é gravada num log de auditoria, e a transição
roda numa transação com trava de linha (`FOR UPDATE`), então duas operações
concorrentes serializam em vez de cobrar em dobro.
**Provedores atrás de uma interface.** `autorizar`, `capturar`, `estornar`,
`cancelar`, `consultar`, `verificarWebhook` — o serviço nunca conhece o provedor
concreto. Adicionar um provedor é escrever um adaptador e registrá-lo. O cliente
da Stripe é injetado, o que deixa o adaptador testável sem rede.
**Assinatura de webhook obrigatória.** Sem assinatura válida, o evento não
existe: 401 e nada roda. A Stripe verifica com `constructEvent` sobre o corpo
guarda o corpo cru justamente para a assinatura conferir byte a byte.
**Reconciliação com o provedor como fonte da verdade.** Se um webhook se perde,
`/reconciliar` consulta o estado no provedor e avança o local até alcançá-lo —
sempre por uma transição válida. Uma divergência que a máquina de estados não
aceita não é "consertada" às escondidas: fica visível.
se cair num objeto por engano, a máscara pega.
**PIX: o QR é real, a liquidação é simulada.** O BR Code ("copia e cola") é
gerado conforme o padrão EMV/Banco Central — formatação TLV fechada por
CRC16-CCITT —, então um app de banco leria o payload. O que é sandbox: a **chave
PIX** é simulada (uma aleatória é só um UUID, não registrada no DICT, e por isso
não recebe dinheiro real) e a **confirmação** vem de um webhook assinado de
teste, não de um PSP. A cobrança PIX reaproveita a mesma máquina de estados e a
mesma idempotência de webhook do resto do gateway (evento duplicado não liquida
derruba o processo no boot, não na primeira requisição.
## Escopo: o que fica de fora
Isto é um estudo de arquitetura em **sandbox**. Um gateway de produção de
verdade exigiria, além do que está aqui:
conformidade, escopo reduzido e evidências. Aqui não há nenhuma.
- **TLS obrigatório** ponta a ponta e HSTS — este projeto sobe em HTTP local.
certificado. Nós já não armazenamos, mas sem as garantias formais.
- **3-D Secure / SCA** e o fluxo de autenticação do portador.
- **Fila de webhooks de entrada**: os webhooks dos provedores são processados de
forma síncrona e idempotente (o provedor re-tenta). A notificação de saída
para a loja já tem outbox, backoff e reenvio.
- **Auditoria imutável** (append-only assinado) e retenção/observabilidade.
- **Antifraude, limites, chargebacks e disputas**, reconciliação financeira
- **PIX de verdade**: registrar a chave no **DICT** do Banco Central via um PSP
licenciado, integração com a API PIX (mTLS, certificados, homologação),
cobrança dinâmica (payload com URL do PSP) e devolução (`/pix/devolucoes`).
Aqui a chave é simulada e a liquidação vem de um webhook de sandbox.
## Estado
- [x] Bootstrap: Fastify, Kysely, Docker, migração, esquema e envelope de erro
- [x] Máquina de estados com transições válidas explícitas
- [x] Provedores (interface + Stripe + fake) e verificação de assinatura
- [x] Serviço de pagamento, idempotência e webhooks
- [x] PIX (sandbox): chave, cobrança com BR Code + QR e confirmação por webhook
- [x] Chave da API entre serviços, Dockerfile, health check com banco, rate limit nos webhooks
- [x] Adaptador Mercado Pago: cartão parcelado, Pix real, webhook com assinatura oficial
- [x] Referência do pedido, consulta por pedido e notificação assinada para a loja (outbox)
- [x] Deploy como código (Railway/Render), CI e teste de ponta a ponta em sandbox (`npm run teste:sandbox`)
- [ ] Publicar na Railway e rodar o teste de sandbox com as credenciais de teste do Mercado Pago

=====REPO Gerenciador_Tarefas=====
DESC: Gerenciador de tarefas com dependencias, subtarefas e recorrencia. Laravel + Inertia + React + TypeScript.
# Gerenciador de Tarefas
Um gerenciador de tarefas que vai além do CRUD: tarefas se organizam em
subtarefas, **dependem umas das outras** (não dá para concluir B antes de A) e
**se repetem** (diária, semanal ou com intervalo próprio), gerando a próxima
## Stack
- **Laravel 13** (PHP 8.3) + **Inertia 3** + **React 19** + **TypeScript**
- **Pest** para os testes, **Larastan nível 9** e **Pint** no PHP
- **ESLint** (type-checked) e **Prettier** no front
## Como rodar
Pré-requisitos: PHP 8.3+, Composer, Node 20+ e Docker.
### Verificação de e-mail em desenvolvimento
O `User` implementa `MustVerifyEmail`, então uma conta nova precisa verificar o
e-mail antes de chegar ao painel. Em desenvolvimento o e-mail não sai de
verdade: o link cai em `storage/logs/laravel.log`. Procure por `verify-email` no
fim do arquivo e abra a URL.
## Qualidade
## Decisões
**Os testes rodam contra Postgres, não SQLite.** O padrão do Laravel é SQLite em
memória — mais rápido, e errado para este projeto: concluir uma tarefa com
dependências vai precisar de `SELECT ... FOR UPDATE`, que o SQLite ignora. O
teste passaria sem provar nada. O `docker compose up` cria o banco
**Larastan no nível 9, com `checkModelProperties`.** É o nível que pega chamada
em valor possivelmente nulo e `mixed` circulando solto — os dois erros mais
comuns em Laravel. O `checkModelProperties` confere se cada campo usado numa
factory ou query existe mesmo no model, em vez de descobrir no runtime.
**Os testes ficam fora da análise estática.** O Pest liga o `$this` ao `TestCase`
em tempo de execução (`pest()->extend(...)`), coisa que o analisador não tem como
saber: eram 27 falsos positivos. Teste se verifica rodando, que é mais forte.
**`Autenticado::de($request)` em vez de `$request->user()`.** O tipo de
`$request->user()` é nulável e o analisador não sabe que o middleware `auth` já
garantiu o usuário. O helper resolve isso num lugar só e falha alto se a rota for
montada sem o middleware — melhor que seguir com um usuário fantasma e gravar
**Domínio em português, scaffold do Breeze em inglês.** O que eu escrevo
fica como veio. Traduzir o scaffold só criaria divergência com o upstream.
## Isolamento por usuário
Duas camadas, porque uma sozinha falha em silêncio:
- **Escopo global (`EscopoDoDono`)** prende toda consulta ao usuário logado. O
registro dos outros nem é encontrado, então buscar id alheio dá **404, não
403** — 403 já confirmaria que o id existe. Sem ninguém logado o escopo
falta de contexto. Trabalho interno (fila, console) sai disso de propósito com
- **Policy** autoriza registro a registro, para o dia em que alguém consultar
sem o escopo. Uma trava só é trava enquanto ninguém puder contorná-la por
O `user_id` nunca vem do formulário — sempre de quem está logado. Um teste manda
`user_id` de outra conta no corpo e confirma que o registro nasce do remetente.
## O que diferencia de um CRUD
**Dependência é grafo, não FK.** Se A depende de B e B de A, nenhuma das duas
conclui nunca — o deadlock fica gravado no banco. Por isso o ciclo é barrado na
**criação** da dependência, com uma busca em profundidade que parte da tarefa
alvo e procura voltar à origem. O auto-ciclo (A→A) é barrado por um `CHECK` no
**Concluir é transação, não `update`.** A verificação "todas as dependências
concluídas?" e a gravação acontecem dentro de uma transação com
`SELECT ... FOR UPDATE` na linha. Sem o lock, duas requisições simultâneas leriam
"ainda pendente" ao mesmo tempo e concluiriam A e B que dependem uma da outra,
furando a regra. (É por isso que os testes rodam em Postgres — no SQLite o lock
**Recorrência gera ao concluir, não por cron.** Concluir uma tarefa diária cria
como concluída. Ocorrência é registro, não mutação — o histórico do que foi
**Serviços de domínio ignoram o escopo de dono.** O escopo global é para as
recebem tarefas já autorizadas pelo controller e rodam também fora de requisição
(fila, console, teste), onde não há usuário logado e o escopo esconderia tudo.
Suas queries internas usam `withoutGlobalScopes()` de propósito.
## Correções feitas no scaffold
O que o Breeze gerou não estava pronto para o nível de qualidade do projeto:
- **`@vitejs/plugin-react@4` não suporta o Vite 8** que ele mesmo pediu — o
`npm install` falhava de verdade. Subi para a versão 6 em vez de usar
- **React 18 → 19.** A atualização otimista da interface usa `useOptimistic`, que
é hook do React 19. O Inertia 3 pede React 19 também.
- **`@tailwindcss/vite` (v4) era dependência fantasma**: o `vite.config` nem a
referenciava, e os arquivos usam Tailwind 3.
- **`import './bootstrap'` apontava para um arquivo que não existe.** Ele
configurava o axios, que nem está instalado — o Inertia traz o próprio cliente.
- **`window.axios` era declarado em `global.d.ts`** e não existe em runtime.
- **`User` não implementava `MustVerifyEmail`**, embora o Breeze trouxesse as
telas e o middleware `verified` estivesse no painel. O middleware checa a
interface antes de exigir a verificação: era proteção que não protegia nada.
- **O `Controller` base do Laravel 11+ vem sem `AuthorizesRequests`**, então
`$this->authorize(...)` estourava em vez de autorizar. Só apareceu no teste de
caminho feliz — pela HTTP o escopo global barra antes, e a policy nunca era
- **A suíte dependia de `npm run build`**: o blade monta a página com `@vite`,
que procura o arquivo no manifest. Resolvido com `withoutVite()` no
`beforeEach` — o que se testa aqui é o backend, não o bundle.
## Estado
Construído em fatias, com um PR por fatia:
- [x] Bootstrap: Laravel + Inertia + React + TS, Docker, análise estática e testes verdes
- [x] Isolamento por usuário: escopo global (falha fechada), policy e projetos
- [x] Tarefas: prioridade, prazo, tags, projeto e subtarefas
- [x] Dependências: grafo, ciclo barrado e conclusão transacional
- [x] Recorrência: diária, semanal e com intervalo próprio
- [x] Visões (hoje, atrasadas, por projeto), filtros, busca e atualização otimista

=====REPO HTML1=====
DESC: Exercicios da primeira aula de HTML

=====REPO JAVA1=====
DESC: 12/08

=====REPO JS.4=====
DESC: Aula do dia 26/05

=====REPO JS1=====
DESC: Java Script

=====REPO JS3=====
DESC: AULAS do dia 19/05

=====REPO Monitoramento_APIs=====
DESC: Monitor de uptime e latencia de APIs: checks agendados, deteccao de incidente e alertas sem spam
# Monitoramento de APIs
Monitor de disponibilidade e latência de endpoints HTTP. Cadastra um endereço,
checa de tempos em tempos, guarda o histórico, agrupa as falhas em incidentes e
avisa por e-mail ou webhook quando algo cai — e quando volta.
É a ideia de um Uptime Kuma, escrita do zero para entender as partes que
costumam ficar escondidas: como distribuir checks entre vários workers sem
duplicar, como guardar série temporal sem a tabela crescer para sempre, e como
avisar de uma queda sem transformar a caixa de entrada em log.
## O que ele faz
- Cadastro de endpoints com método, cabeçalhos, corpo, status esperado, limite de
- Checagem agendada rodando num worker separado da API
- Assertivas de **conteúdo**, não só código HTTP: texto no corpo, expressão
regular, caminho no JSON e cabeçalho da resposta
- Histórico de latência e status, com agregação por hora e retenção configurável
- Uptime por período de até 90 dias
- Detecção de incidente por falhas seguidas, com fechamento por sucessos seguidos
- Alerta por e-mail e webhook na abertura e no fechamento do incidente
- Painel web com farol de situação, gráfico de latência e linha do tempo
## Como rodar
O painel roda separado em desenvolvimento, com proxy para a API:
Em produção não são dois servidores: `npm run painel:build` gera o pacote e o
próprio Fastify passa a servi-lo em `/`.
Os testes usam o banco `monitoramento_teste`, criado junto com o container.
## Endpoints
Exemplo de cadastro com assertiva de conteúdo:
## Como está organizado
## Decisões
### Agendamento no Postgres, sem fila
Já tenho uma fila de jobs sobre Redis
escrita à mão, e o reflexo era reaproveitá-la aqui. Não reaproveitei: check
periódico não é job avulso, é um cursor que se reagenda sozinho. Modelar como
job significaria reenfileirar a cada execução e carregar uma dependência de
O `skip locked` deixa vários workers rodarem sem coordenação externa: quem chega
depois pula as linhas travadas em vez de esperar. E o `reservado_ate` cobre a
falha: worker que morre no meio do check tem a reserva vencida, e o monitor volta
para a fila no ciclo seguinte — sem rotina de limpeza, sem heartbeat.
**O custo:** cada ciclo é um `UPDATE` no banco. Com dezenas de milhares de
monitores, uma fila em memória sairia mais barata. Nessa escala, essa decisão
O próximo check parte de `now()`, não do horário que estava agendado. Somar ao
horário antigo mantém a cadência exata, mas depois de uma parada longa faria o
worker disparar de uma vez todos os checks atrasados, justo em cima de um alvo
### Histórico cru mais agregado por hora
`resultados` guarda cada check. `agregados_hora` guarda total, sucessos, p50, p95
e máximo de cada hora fechada. A divisão é fixa: **o agregado responde pelas
horas fechadas, o cru só pela hora corrente**. Como as duas fontes nunca cobrem a
mesma hora, não existe caminho para contar um check duas vezes.
O motivo é tamanho. Noventa dias de um monitor de 30 em 30 segundos são cerca de
260 mil linhas cruas contra 2160 de agregado. A retenção apaga o cru e mantém o
agregado, então o uptime de 90 dias continua respondendo com retenção de 30 dias.
A agregação é um `insert ... on conflict do update` com janela de 48 horas, então
pode rodar quantas vezes precisar e ainda refaz sozinha qualquer hora que ficou
para trás por causa de um worker derrubado.
Índices: `BRIN` em `resultados.verificado_em`, porque a tabela só cresce em ordem
de tempo e o índice de faixa cabe em alguns kilobytes onde o btree custaria
### Uptime que não arredonda para cima
Duas escolhas que parecem detalhe e não são:
**Período sem nenhum check devolve `null`, não 100%.** Monitor recém-criado, ou
período em que o worker esteve parado, não esteve no ar — não se sabe. Retornar
100 seria a mentira mais confortável e mais cara deste sistema.
**A conta trunca em vez de arredondar.** 99,996% arredondado vira 100% e some com
quatro falhas reais. Só devolve 100 quem não falhou nenhuma vez.
Pelo mesmo motivo o resumo **não** devolve percentil do período: percentil de
período não é recuperável a partir de percentis horários, e uma média de p95
daria um número que parece certo e não é. A latência aparece na série por hora,
onde cada ponto tem o percentil daquela hora.
**Limitação conhecida:** o uptime é a razão entre checks bem-sucedidos e checks
totais, não ponderado por tempo. Como os checks são equidistantes, os dois
números coincidem na prática — mas se o intervalo mudar no meio do período, ou se
o worker ficar parado, a razão passa a mentir um pouco. Ponderar por tempo exigiria
reconstruir a linha do tempo a partir dos incidentes, e não valeu a complexidade.
### Incidente decidido por função pura
`decidirTransicao(incidenteAberto, sequencias, politica)` não toca em banco, rede
nem relógio. Recebe se há incidente aberto e as sequências atuais, devolve
A sequência é **derivada do histórico**, não guardada num contador no monitor.
Contador e histórico discordarem depois de um worker morrer no meio seria o pior
tipo de bug para depurar aqui, e a leitura custa `max(falhas_para_abrir,
sucessos_para_fechar)` linhas de um índice que já existe.
A unicidade não fica na aplicação. O índice único parcial
torna dois incidentes abertos no mesmo monitor impossíveis. O `on conflict do
nothing` aponta para ele, então abertura concorrente vira um incidente só.
### Alerta sem virar spam
Três camadas, e a primeira é a que mais importa:
1. **Só a borda do incidente enfileira aviso.** Falha repetida enquanto o alvo
está fora não gera nada. Uma queda de meia hora rende dois avisos, não um a
2. **Chave única `(incidente, evento, canal)`** no banco. Mesmo com dois
processos despachando, o segundo não cria linha.
3. **Reenvio com espera crescente**, e só para falha temporária.
Sobre o que é temporário: `4xx` é permanente e desiste na hora, exceto `408` e
`429` — os dois códigos da família que literalmente pedem para tentar de novo.
Endereço que responde 404 não vai passar a existir na próxima tentativa.
O webhook vai assinado com HMAC-SHA256 sobre os bytes exatos do corpo, no
### Cliente HTTP escrito na mão
O executor usa `node:http` e `node:https` direto, não `fetch`. O motivo é a
guarda de rede: preciso conectar **no IP que já foi conferido**, e não no que o
DNS resolver de novo na hora de abrir o socket. Com `http.request` dá para passar
o IP como host mantendo `Host` e `servername` do nome original, então o
certificado continua sendo validado contra o nome e não contra o IP.
Redirecionamento também é seguido na mão, para a guarda rodar de novo a cada
retirados. Trocar de host é trocar de destinatário.
- O corte de 1 MB no corpo vale **depois** de descomprimir. Contar bytes antes do
gunzip deixaria uma bomba de compressão passar.
- A ordem de julgamento é status, conteúdo e só então latência. Uma resposta 500
lenta é reportada como status: o motivo errado manda o plantão para o lado
## Segurança
O ponto crítico deste projeto é **SSRF**. Um serviço que busca URL digitada pelo
usuário é, por construção, um proxy para a rede interna: bastaria cadastrar
` e ler credencial de instância pela
`src/seguranca/rede.ts` barra as faixas privadas, loopback, link-local (onde mora
o endereço de metadados das nuvens), CGNAT, multicast e reservadas. Além delas:
- `::ffff:127.0.0.1` — loopback disfarçado de IPv6
- `2002::/16` (6to4) e `64:ff9b::/96` (NAT64) — carregam um IPv4 embutido que
A checagem roda no cadastro, **de novo na hora de conectar** (o DNS pode
responder público agora e privado no próximo check) e **a cada redirecionamento**.
O endereço do webhook de alerta passa pela mesma guarda — sem isso o cadastro de
canal seria a porta dos fundos do que a rota de monitor fecha na frente.
### Limites conhecidos
Coisas que eu preferiria dizer do que esconder:
- **ReDoS na assertiva `corpo_regex`.** O padrão vem de um operador autenticado,
mas roda contra corpo de terceiro. O que existe hoje é limite de tamanho no
padrão e no trecho analisado (64 KB), o que reduz o estrago sem eliminá-lo. A
solução completa seria RE2 ou um worker descartável com timeout, e nenhuma das
duas me pareceu valer o custo neste serviço.
disco, mas um XSS na página conseguiria lê-lo. Quem segura essa ponta é a CSP.
cabeçalho, mas quem termina TLS é a camada da frente.
- **Certificado do alvo é sempre validado.** Não há opção de monitorar endpoint
### Backup
A restauração precisa de um **banco vazio**. O dump não traz `DROP`, então jogá-lo
por cima de um banco que já tem as tabelas só produz erro de objeto duplicado —
testei, são 31 erros e nenhum dado restaurado:
Depois é só apontar a `DATABASE_URL` para o banco restaurado, ou renomear os dois.
Duas observações. A `CHAVE_CIFRA` **não** está no banco: sem ela, os cabeçalhos e
segredos restaurados são bytes inúteis — guarde as duas coisas juntas. E o dump
já que o `agregados_hora` preserva o histórico
## Testes
160 testes, divididos entre lógica pura e integração contra o Postgres de
- **Guarda de rede** (34): uma tabela de endereços internos e públicos, incluindo
os disfarces 6to4, NAT64 e IPv4 mapeado em IPv6.
- **Executor**: sobe servidor HTTP real e troca só a peça de resolução de
endereço, porque a guarda recusa loopback de propósito — todo o resto do
caminho de produção continua rodando. Cobre gzip, corte de corpo, timeout,
redirecionamento para rede interna e credencial que não viaja entre hosts.
- **Concorrência do agendador**: não se contenta com dois workers em paralelo,
que podem serializar e passar à toa. O teste segura o lock numa transação
aberta e exige que a reserva devolva as outras linhas em menos de um segundo.
Conferi que ele estoura por timeout se o `skipLocked()` for removido.
- **Incidente**: sobe e desce nas bordas exatas, alvo instável que alterna sem
nunca abrir, sucesso no meio da queda adiando a abertura, falha no meio da
recuperação segurando o fechamento, e quatro aberturas em paralelo gerando um
- **Uptime**: agregação repetida sem duplicar, resultado atrasado reescrevendo a
hora, hora em andamento que não é agregada, retenção preservando o agregado.
- **Alerta ponta a ponta**: seis checks com o alvo fora geram um aviso, não seis.
Além da suíte, o fluxo foi verificado com os processos reais rodando contra a
internet — é assim que apareceu um erro que os testes não pegavam: host
inexistente vinha marcado como `bloqueado`, o que manda procurar problema na
guarda de SSRF quando o que existe é um host errado no cadastro. Virou `conexao`,

=====REPO PHP04=====
DESC: 07?08

=====REPO PHP2=====
DESC: 02/08

=====REPO PHP3=====
DESC: 04/08

=====REPO PHP5=====
DESC: 11/08

=====REPO pirate-battle=====
DESC: Pirate Battle — desafio de desenvolvimento de jogos da Jungle Gaming
# Pirate Battle
A single-player, top-down naval shooter for the browser. Sail between islands, sink Chasers and Shooters, and log your best battles in the Captain's Log.
Built with React, strict TypeScript and PixiJS. Ranking and match history come from REST APIs mocked with MSW and consumed through Axios and TanStack Query. Playwright covers end-to-end flows and visual regression.
- Test report: `reports/playwright/index.html` (open with `npx playwright show-report reports/playwright`)
## Requirements
- Chromium for Playwright (`npx playwright install chromium`)
No environment variables are needed for development or the production build. The only variable is `VITE_TEST_HOOKS`, which the `e2e` mode sets through the committed `.env.e2e` file to expose the test instrumentation described below. Production builds never include it.
## Commands
## Controls
**Mobile orientation:** landscape is the supported orientation. Portrait still works: the whole arena is fitted at the top and the touch pads move below it, with a hint to rotate the device.
## Gameplay configuration
Options exposed to the player (persisted under `pirate-battle:settings:v1`):
Each enemy destroyed by the player's cannons scores one point.
## Network scenarios (MSW)
The mock API runs in the browser through a service worker in development, tests and the deployed build. Confirmed records and pending submissions persist in `localStorage`, so they survive refresh.
**Select a scenario** with the **Network** button in the bottom-left corner of every menu screen, or open the app with (for example ). **Reset data** in the same dialog restores the seeded state: it clears confirmed records, pending saves, the last result, the Query cache and the scenario. Your settings and player identity are kept.
### Reproducing the failure cases
1. **Lost acknowledgment:** select *Lost acknowledgment*, play until the battle ends. The result shows *Saving...* while the first request times out, then the automatic retry receives the stored record (HTTP 200) and shows *Saved*. Both tabs list the match once.
2. **Outage at the finish:** select *Offline at finish* and finish a battle. The result shows *Not saved yet* with **Retry save**. Reload: the result and the pending save are still there, and the menu says a battle is waiting. Start another battle to confirm the game stays playable. Switch back to *Normal*: the pending save is sent on the next load or with **Retry save**, and it appears once in each tab.
3. **Stale responses:** select *Out-of-order responses*, open Ranking and page forward and back quickly. The slow response for an abandoned page never replaces the page on screen.
## Test instrumentation
Builds made with `--mode e2e` expose `window.__pirateBattle`. Tests use it to:
- seed the next match (`seed`, starting positions of the player and enemies),
- switch to a manual clock and advance simulated time,
- read an observation of the simulation, renderer and input state.
It never applies damage, points, winners or API results. Combat tests press real keys or dispatch real touch events, and the rules, collisions and renderer run unchanged.
## Testing
`npm run e2e` runs 13 spec files (the 12 required flows plus visual regression) in two projects: **desktop-chromium** (1280 × 720, DPR 1) and **mobile-chromium** (Pixel 7 landscape, touch). Every test starts in a fresh browser context. The HTML report, JSON results and failure traces go to `reports/playwright/` and `test-results/`.
Visual baselines are versioned in `tests/e2e/__screenshots__/` and were generated on macOS. Fonts differ between operating systems, so regenerate them with `npm run e2e:update` on another OS.
## Performance
See reports/profiling/README.md for the method, environment, raw samples and findings.
## Assets and licenses
- Game art, UI atlas, sounds and the Jungle Gaming logo come from the challenge repository (junglegaming/game-developer-challenge) and are used as supplied.
- No third-party art, fonts or sounds were added. Text uses system fonts (Arial and Trebuchet MS stacks).
## Known limitations
- Visual baselines depend on the operating system's fonts.
- Audio starts after the first click or tap, as browsers require.

=====REPO Plataforma_Bancaria=====
DESC: Fatia de core banking em C#/.NET 10: contas, ledger imutavel, saldo reconciliavel e concorrencia com trava pessimista
# Plataforma Bancária
Uma fatia de core banking: contas, ledger, saldo e extrato. O ponto não é o CRUD de conta —
é o que um sistema que guarda dinheiro precisa ter para não perder nem inventar nenhum:
lançamento imutável, saldo que se prova contra o ledger, e duas requisições simultâneas
sacando da mesma conta terminando do único jeito certo.
## Estado atual
Completo: conta, ledger, movimentação, transferência atômica, bloqueio, encerramento,
extrato paginado e o Core de Crédito usando a conta como produto.
A **extração de documentos financeiros** fecha o ciclo: o boleto entra como arquivo, atravessa
a fila, vira campos conferidos por dígito verificador, passa por olho humano quando a
confiança não fecha, e sai como um débito na conta.
Há uma **interface web** em `web/`: conta, extrato, transferência, empréstimo, pagamento de
boleto por upload, bloqueio e a conciliação do ledger. E, em desenvolvimento, documentação navegável da API em **`/docs`**
— fora de desenvolvimento ela não sobe: o contrato da API não é segredo, mas uma interface
que dispara requisição de verdade não precisa estar exposta no servidor que guarda dinheiro.
## Como rodar
container, e dentro de `ConnectionStrings__Banco`. Têm que ser a mesma.
O worker de extração é um segundo processo, e sobe separado:
Sem ele o upload funciona e o documento fica em `Recebido` para sempre — o que é
exatamente o que se espera de uma fila sem consumidor.
O SQL Server sobe na porta **1434**, e não na 1433. O Core de Crédito
roda o próprio banco na porta padrão, e os dois sobem juntos quando se quer ver a
### A interface
Precisa de Node 20+. Com as duas APIs no ar:
`npm run semear` imprime os ids das contas criadas — é com eles que se entra no app.
Sem ele o banco sobe vazio e não há o que olhar.
A origem ` precisa estar em `Web__Origens__0` nos `.env` **das duas
APIs**, senão o navegador barra as chamadas antes de elas saírem.
### Testes
Os de unidade não precisam de nada. Os de integração sobem um SQL Server próprio via
Testcontainers, então precisam do Docker no ar — e não encostam no banco de desenvolvimento.
## Camadas
A dependência anda em um sentido só: `Api → Aplicacao → Dominio`, e a `Infraestrutura` entra
pela `Aplicacao`. A `Api` só encosta na `Infraestrutura` no registro da injeção de
## O ledger
Toda movimentação é uma linha nova. Não existe `UPDATE` no saldo por fora de um lançamento,
e não existe caminho para alterar ou apagar um lançamento — estorno é uma linha em sentido
contrário, e não a edição do original.
### O saldo é um cache, e a conferência é explícita
O saldo mora na linha da conta, gravado na mesma transação do lançamento. Não é a verdade —
o ledger é. É um cache, e existe porque a alternativa honesta, somar o ledger a cada
movimentação, faria o custo de um saque depender de quantos saques já houve: uma conta com
dez mil lançamentos leria dez mil linhas, sob trava, para gravar a décima mil e uma.
Por isso o agregado **não carrega o ledger**. `Conta` guarda `Saldo` e `UltimaSequencia`, os
dois campos de que precisa para produzir o próximo lançamento em tempo constante.
Cache mente quando ninguém confere, então a conferência é uma rota:
4. a corrente fecha: cada `SaldoDepois` é o anterior mais o próprio efeito.
Os quatro juntos, e não um. Saldo batendo com a soma não basta — dois lançamentos
adulterados que se anulem dariam a mesma soma. É por isso que o `SaldoDepois` fica gravado:
ele transforma a conferência numa verificação de corrente com `LAG`, em vez de uma soma que
não enxerga esse caso. Tem teste que adultera exatamente assim, por fora da API, e exige que
### `SaldoDepois` também paga o extrato
Guardado, ele deixa o extrato mostrar saldo corrente linha a linha sem recalcular nada — e
## Concorrência: trava pessimista, e por quê
A leitura da conta num caminho que vai movimentar passa por `PorIdParaMovimentar`, que lê
com `WITH (UPDLOCK, ROWLOCK)` dentro de uma transação em `READ COMMITTED`. A linha fica
**Por que não lock otimista.** Debitar é ler-decidir-gravar sobre a *mesma linha*, e a
contenção é alta justamente onde importa. Com `rowversion`, duas transferências simultâneas
na mesma conta colidem, entram em repetição, e sob contenção real isso vira latência
explodindo — cada tentativa refaz o trabalho para descobrir de novo que perdeu. Com trava, o
banco enfileira: uma passa, a outra lê o saldo já debitado e recebe **saldo insuficiente**,
que é a resposta de negócio correta e não um erro técnico a ser reprocessado.
**Por que não `SERIALIZABLE`.** O que precisa de proteção aqui é uma linha específica sendo
lida e regravada, e a trava explícita já resolve isso. `SERIALIZABLE` cobriria o mesmo caso
pegando travas de faixa em tudo que a transação encostasse, encarecendo qualquer consulta de
extrato que rodasse junto para proteger contra leitura fantasma — que aqui não existe, porque
ninguém decide nada a partir de um conjunto de linhas.
**O preço.** A trava só vale dentro de uma transação, então quem lê para movimentar tem que
abrir uma. E a transferência trava duas contas na mesma operação — o que exige ordem de
### A rede embaixo da trava
Há um índice único em `(ContaId, Sequencia)`. Ele não é redundante com a trava: é o que pega
a trava tendo falhado. Se um caminho novo esquecer o `UPDLOCK`, ou abrir a transação no
lugar errado, duas gravações concorrentes que leram o mesmo saldo tentam gravar a mesma
posição, e o banco recusa a segunda. Sem ele, a falha da trava viraria dinheiro duplicado em
Isso apareceu num teste. A primeira versão do teste de dois saques simultâneos verificava só
os códigos de status — e **passava com o `UPDLOCK` removido**, porque os dois saques
colidiam no índice único e um deles voltava 409 mesmo assim. Estava provando o índice, não a
trava. O teste hoje verifica o *motivo* da recusa: tem que ser "saldo insuficiente", que só
acontece se a segunda requisição decidiu depois de a primeira terminar.
saques em contas diferentes não disputam entre si — passa nos dois casos, e é isso mesmo que
## A transferência
Um débito na origem e um crédito no destino, dentro de uma transação só. Ou as duas linhas
### Débito antes do crédito
O débito é o único dos dois que pode ser recusado, e ele acontece primeiro. Creditar antes
deixaria o destino com dinheiro por um instante, e o tratamento de "não tinha saldo" viraria
um desfazimento em vez de uma recusa. Tem teste de unidade que troca a ordem e verifica que
Os dois lançamentos saem de um método só, no domínio. Se a montagem morasse no caso de uso,
nada impediria um caminho novo de creditar valor diferente do que debitou.
### Ordem de aquisição de trava
É a parte que faz a trava pessimista funcionar em vez de travar o sistema sozinho.
Uma transferência de A para B trava A e depois B. Uma de B para A, ao mesmo tempo, travaria
B e depois A — e cada uma ficaria esperando a trava que a outra já tem. O SQL Server detecta,
mata uma como vítima de deadlock, e uma operação perfeitamente correta vira erro 500.
As contas são travadas **sempre na ordem do id**. Todo mundo pega as travas na mesma
sequência, então quem chega depois espera na primeira e não no meio. A ordem em si não
precisa significar nada — precisa só ser a mesma em todo processo, e a comparação de `Guid`
no .NET é determinista e igual em qualquer máquina.
Isso não é teoria. Dois testes disparam vinte pares cruzados de `A→B` com `B→A`, e um ciclo
os dois falham e a suíte leva 17 segundos** — o tempo que o banco gasta detectando os
### A chave do cliente não desce para as pernas
A chave de idempotência vale por conta, e a perna de crédito cai numa conta que nunca viu
essa chave. Gravá-la lá faria uma operação qualquer do dono do destino, que por acaso usasse
a mesma chave, colidir com uma transferência que não tem nada a ver com ele.
As pernas carregam uma chave derivada do id da transferência —
registro da transferência, única dentro da conta de origem.
### Por que a transferência é um registro próprio
Poderia ser só dois lançamentos parecidos ligados por um id. Vira tabela por duas razões: a
chave de idempotência é uma só para a operação inteira e precisa de um lugar onde caiba uma
adivinhar quais dois lançamentos, em contas diferentes, formavam o par.
## Estado da conta
A tabela de transições é explícita, e a ausência de uma aresta é proibição, não omissão. Com
condicionais espalhadas pelos métodos, "a conta encerrada pode voltar?" viraria uma pergunta
que só o depurador responde. Tem teste que percorre os nove pares do produto cartesiano
contra uma cópia da tabela escrita à parte — divergência entre as duas versões acusa erro de
### Bloqueio impede movimentar, não consultar
Bloquear não mexe no ledger nem no saldo: a dívida e o histórico continuam exatamente onde
estavam, e o extrato continua consultável. O que muda é só a permissão de gravar linha nova.
**Crédito também é barrado**, e não só débito. Conta sob investigação que ainda recebe
dinheiro vira caixa de passagem justamente enquanto está sendo investigada. Efeito colateral
útil: isso barra transferência com destino bloqueado sem que a transferência precise saber
que existe bloqueio — a conferência mora no agregado, no caminho de todo lançamento.
Numa conta bloqueada e sem dinheiro, a recusa é do bloqueio e não do saldo. A ordem das
conferências é deliberada: o bloqueio é o problema real, e o saldo é consequência de nada.
### Encerrar exige saldo zero
Encerrar com saldo deixaria dinheiro sem dono numa conta que ninguém mais movimenta. Quem
quer fechar tira o dinheiro antes — e essa saída vira lançamento, como qualquer outra.
conta abre outra, e as duas histórias ficam separadas.
### A trilha de estados é append-only, como o ledger
Bloqueio por suspeita é um evento que alguém vai ter que explicar depois. Guardar só o estado
atual responderia "está bloqueada" sem responder desde quando, por quê, nem a mando de quem —
então cada mudança grava uma linha com motivo, operador e instante, e motivo é obrigatório.
A trilha é ordenada por sequência, e não por data: bloquear e desbloquear na mesma requisição
gravariam o mesmo instante, e a ordem sairia indefinida justamente onde precisa ser lida como
Mudar estado passa pela **mesma trava** das movimentações. Bloquear enquanto um saque está no
meio do caminho é exatamente o momento em que o bloqueio precisa funcionar: sem a trava, o
saque leria a conta ativa, o bloqueio gravaria, e o saque gravaria depois — dinheiro saindo
de uma conta que já estava bloqueada.
Não há chave de idempotência aqui: a operação já é idempotente por construção. Bloquear duas
vezes, a segunda é recusada pela máquina de estados, porque `Bloqueada` não vai para
### Desbloqueio é POST, não DELETE do bloqueio
desbloquear exige motivo — quem liberou uma conta bloqueada por suspeita precisa explicar
tanto quanto quem bloqueou —, e corpo obrigatório em `DELETE` é frágil: o próprio ASP.NET
Core recusa inferir corpo nesse verbo, e proxies costumam descartá-lo.
## O extrato
Ordenado do mais recente para o mais antigo, filtrado por período, paginado por marcador.
A resposta traz as linhas e um `proximaPagina` — um texto opaco que o cliente devolve para
continuar de onde parou. Quando ele vem nulo, acabou.
### Marcador, e não `OFFSET`
Extrato é uma lista que cresce por cima. Com `OFFSET`, um lançamento novo entre duas
páginas empurra tudo para baixo e o cliente vê a mesma linha duas vezes — sem erro, sem
aviso. O marcador ancora na linha, e não na contagem.
O outro motivo é custo: `OFFSET 10000` faz o banco ler dez mil linhas para descartá-las. O
marcador faz uma busca direta, e a página quinhentos custa o mesmo que a primeira.
### O marcador tem duas colunas, e as duas são necessárias
`CriadoEm` sozinho repete: o instante vem do relógio no começo do pedido, e dois lançamentos
na mesma conta podem cair no mesmo tick. `Sequencia` sozinha não serve porque não é ela que
ordena o extrato — a ordem é cronológica, e a sequência só desempata. Juntas formam ordem
total, porque a sequência é única dentro da conta.
O predicado sai escrito para o índice: a comparação principal em `CriadoEm`, e a sequência
### O índice ganhou uma terceira coluna
A sequência entra como **coluna-chave**, e não como coluna incluída. Como coluna incluída
ela seria lida, mas não ordenada, e cada página custaria uma ordenação do período inteiro.
Sendo chave, a ordem do índice é a ordem do extrato e o banco continua a busca de onde
### Não há total de linhas, de propósito
Contar o período inteiro é justamente a consulta que fica cara quando a conta tem milhares
de lançamentos — e seria paga em toda página, para mostrar um número que muda entre uma
página e outra. Em troca, a consulta pede `tamanho + 1` linhas: se vier a linha extra, há
próxima página. Uma linha a mais resolve o que um `COUNT` custaria.
### O saldo corrente não é recalculado
Cada linha traz o `SaldoDepois` que foi gravado no momento do lançamento. O extrato mostra
saldo corrente sem depender de o cliente ter pedido as páginas anteriores, e sem somar nada.
### Tamanho fora da faixa é recusado, não aparado
Cliente que pede 5.000 e recebe 200 sem aviso conclui que a conta só tem 200 lançamentos no
período. O mesmo vale para marcador de outro período: paginar com ele andaria em cima de um
recorte diferente do que gerou o marcador.
### Conta bloqueada e conta encerrada continuam com extrato
É o outro lado do bloqueio. Cortar o extrato tiraria a informação exatamente de quem precisa
apurar a suspeita, e conta encerrada continua sendo auditável — a obrigação de guardar o
histórico não acaba quando o cliente vai embora.
## O empréstimo como produto da conta
plataforma guarda o dinheiro. Contratado um empréstimo com uma conta daqui informada, ele
Do lado de cá **nada foi adicionado para isso funcionar**. O crédito usa as mesmas rotas de
depósito e saque que qualquer cliente usa, com o mesmo `Idempotency-Key` e o mesmo
`X-Operador` — que aparece no extrato como `credito:desembolso` e `credito:pagamento`, e é
o que permite auditar depois quem mandou movimentar.
Isso é resultado do desenho, e não sorte: a idempotência mora na conta e vale para qualquer
chamador, então o crédito consegue repetir um desembolso interrompido sem creditar duas
vezes. A chave que ele apresenta é derivada do contrato, e o raciocínio inteiro está
O que a plataforma faz questão de continuar fazendo: se a conta não tem saldo para a
parcela, o saque é recusado com 409 e o crédito trata isso como recusa — a parcela fica em
aberto. Conta bloqueada recusa desembolso e cobrança do mesmo jeito, porque a verificação
mora no agregado, no caminho de todo lançamento, e não em cada chamador.
## A interface
React + TypeScript + Vite + Tailwind, em `web/`. Quatro abas: **Conta** (saldo e
movimentação), **Extrato** (paginado, com filtro de período), **Empréstimos** e
**Segurança** (bloqueio, trilha de estados e conciliação).
### A chave de idempotência nasce com o formulário, não com o clique
É o detalhe que faz o cabeçalho valer alguma coisa. A chave é gerada quando o formulário
abre e **sobrevive ao erro**: se a primeira tentativa falhar por rede, a segunda vai com a
mesma chave, e a API devolve o lançamento que já existe em vez de criar um segundo.
Gerada dentro do clique, dois cliques virariam dois depósitos — exatamente o problema que
`Idempotency-Key` existe para impedir. A tela mostra os primeiros caracteres da chave
enquanto o formulário está aberto, para o comportamento ficar visível em vez de implícito.
O mesmo vale para o pagamento de parcela: a chave é guardada por número de parcela, em um
### O saldo é sempre relido do servidor
Nenhuma tela ajusta o saldo em memória depois de uma operação — todas releem a conta. Saldo
calculado no cliente diverge do ledger no primeiro caso que a interface não previu, e o
saldo é justamente o número que não pode estar errado aqui.
### A tela de entrada não é login
Não há autenticação nas APIs: quem sabe o id de uma conta entra nela. Por isso a tela pede
porque passaria a impressão de que valida.
O `X-Operador` sai como `web:`. No extrato dá para separar o que veio da interface
do que veio do Core de Crédito (`credito:desembolso`) ou de um operador interno.
A lacuna está registrada em **O que ainda não está aqui**, que é onde ela pertence.
### A interface fala com as duas APIs, e o banco não chama o crédito
A junção entre os dois serviços acontece **na borda de apresentação**. A dependência entre
eles continua de mão única — crédito → banco —, e fazer o banco chamar o crédito para
montar a aba de empréstimo criaria um ciclo entre os dois.
Um BFF no meio seria a alternativa de manual. Não está aqui porque a única coisa que ele
faria hoje é repassar duas chamadas, e uma peça a mais no caminho do dinheiro precisa
### Recusa e falha não têm a mesma cara
o aviso é âmbar e mostra o motivo que veio no `ProblemDetails`. 5xx e API fora do ar são
falha, aparecem em vermelho, e aí repetir faz sentido. Mostrar as duas iguais faria a
pessoa insistir num pedido que nunca vai passar.
### Os dados de demonstração entram pela porta da frente
`npm run semear` cria as contas chamando as APIs como qualquer cliente, e não com `INSERT`
no banco. Dado semeado por fora do domínio nasceria sem passar pela máquina de estados nem
pelo ledger, e o app mostraria um saldo que a própria tela de conciliação recusaria.
O que a semeadura **não** faz é espalhar os lançamentos no tempo: todos ficam com a data de
hoje. O instante vem do relógio do servidor no momento do pedido, e não do corpo da
requisição — deixar o cliente escolher a data de um lançamento seria abrir a porta para
### A tela do boleto mostra a confiança de cada campo
A porcentagem ao lado de cada campo não é enfeite: ela separa o que foi conferido por dígito
verificador do que foi achado por formato no texto. Quando alguém corrige um campo, a tela
continua mostrando embaixo **o que a máquina tinha lido** — é a informação mais útil da tela,
porque é o que mostra onde a extração erra.
Enquanto o documento está na fila, a tela pergunta de novo a cada três segundos, que é o
ritmo em que o worker acorda. Consulta periódica e não algo em tempo real de propósito: um
canal aberto por documento enviado custaria mais do que os poucos segundos de espera que ele
O `accept` do seletor de arquivos lista PDF, PNG e JPEG, mas isso é comodidade e não
validação — quem decide é o servidor, pelos primeiros bytes. E o seletor é limpo depois de
cada envio, senão escolher o **mesmo** arquivo de novo não dispara evento nenhum e a pessoa
## A extração de documentos
Um boleto entra como arquivo e sai como dado. O caminho é assíncrono de ponta a ponta:
O upload responde **202** e devolve o id. Não espera a extração: ela passa por serviço de
terceiro e leva segundos, e prender a requisição do cliente até terminar entregaria tempo
esgotado justamente nos arquivos grandes — os que mais demoram.
### O tipo do arquivo sai dos bytes, e só deles
Extensão e `Content-Type` são escolhidos por quem envia. Um executável renomeado para
`.pdf`, com `Content-Type: application/pdf`, chega com as duas coisas perfeitas. O que não dá
para escolher são os primeiros oito bytes, e é neles que a decisão se apoia.
E é **lista fechada**, não lista de bloqueio: passa PDF, PNG e JPEG, e o resto é recusado.
Enumerar o que é proibido erra por omissão a cada formato novo que aparece.
chamou precisa trocar o arquivo, não corrigir o pedido.
### O nome do arquivo nunca vira caminho
`../../appsettings.json` é um nome de arquivo válido. O caminho em disco é derivado do hash —
`ab/abc123….pdf` — e o nome original fica só para exibir, depois de perder diretório,
caractere de controle e o que o sistema de arquivos recusa.
Os dois primeiros caracteres do hash viram pasta. Sem isso, uma base com dezenas de milhares
de documentos joga todos num diretório só.
E os bytes ficam **fora do webroot**. Documento financeiro dentro de `wwwroot` vira URL
pública: quem descobrir o nome baixa o boleto de outra pessoa sem passar por lugar nenhum do
### A idempotência é o hash, e é por conta
A chave não vem de quem chama, ao contrário das movimentações: ela já está no arquivo. O
SHA-256 do conteúdo identifica o documento melhor do que qualquer texto que o cliente
inventasse, e não depende de ele lembrar de reenviar a mesma chave. Mesmo boleto duas vezes é
uma extração só, e o reenvio responde **200** em vez de 202.
Mas é por conta, e não global: duas pessoas podem legitimamente receber o mesmo boleto —
conta de luz de imóvel dividido — e cada uma paga a sua. O índice único em `(ContaId, Hash)` é
a rede embaixo da conferência, para o caso de dois uploads simultâneos.
### A fila é o próprio banco
`SELECT` com `WITH (UPDLOCK, READPAST, ROWLOCK)` dentro de uma transação, e a mesma consulta
que escolhe o documento é a que o reserva. Cada dica faz um trabalho:
- **`UPDLOCK`** pega a trava de atualização já na leitura. Sem ela, dois workers leem o mesmo
documento e a extração — que é paga por chamada — sai duas vezes.
- **`READPAST`** é o que faz a fila ser fila: em vez de esperar pela linha que outro worker
travou, o `SELECT` a pula e pega a seguinte. Sem ele, mais processo não dá vazão nenhuma a
mais: o segundo worker fica bloqueado atrás do primeiro.
- **`ROWLOCK`** pede que a trava fique na linha em vez de escalar para a página.
Fila dentro do banco, e não RabbitMQ ou SQS. O banco já está aqui, já é transacional, e a
trava que serializa dois workers é a mesma que serializa duas transferências. Fila externa
traria um componente para operar, um ponto de falha e a dúvida de sempre: o que acontece
quando a mensagem sai da fila e a transação no banco é desfeita. Com a fila dentro do banco,
Passa a valer a pena quando a espera entre chegar e ser processado incomodar, ou quando os
workers estiverem espalhados em máquinas o bastante para a consulta periódica pesar no banco.
Nenhum dos dois é o caso aqui.
### A reserva tem prazo, e é isso que recupera worker derrubado
`Extraindo` não é uma bandeira de "em processamento": é uma reserva com validade. Worker que
morre no meio não devolve nada, e uma bandeira sem prazo deixaria o documento preso até
alguém notar na mão. Passado o prazo, a varredura recolhe e o documento volta a ser elegível.
A volta **gasta uma tentativa**. Documento que derruba o processo derrubaria o próximo também
— se a reserva vencida voltasse de graça, ele reiniciaria o worker em laço e nenhum outro
Esgotadas as três tentativas, o documento para em `Falhou`. É a dead-letter, sem tabela
separada: o estado já diz o que aconteceu, e uma tabela à parte precisaria ser mantida em
### A saída da dead-letter é manual, de propósito
falhou três vezes sozinho falharia na quarta pelo mesmo motivo — reenfileirar automaticamente
só gastaria chamada paga de extração em laço. Alguém olha, arruma a causa e manda de novo.
A rota **exige** que o documento tenha desistido, e isso é mais estrito do que a máquina de
reprocessamento manual pegaria carona nela e arrancaria da mão de um worker um documento que
ele ainda está extraindo. Esse buraco existia, e foi um teste de unidade que o encontrou.
### O conteúdo extraído não vai para o log
Boleto carrega valor, CNPJ, vencimento e nome. Duas consequências práticas:
- A coluna de erro grava o **tipo** da exceção, nunca a mensagem dela. Mensagem de erro de
leitura cita o trecho que não entendeu, e esse trecho é conteúdo de documento.
- O log de extração bem-sucedida registra o id e a confiança, e nem o texto nem o comprimento
dele. Comprimento de campo já diz se o boleto tem valor de três ou de seis dígitos.
Tem teste para isso: o extrator falha com uma mensagem que contém CNPJ e valor, e o teste
afirma que nenhum dos dois aparece no que ficou gravado.
### O extrator é uma porta, com um provedor local embutido
Enquanto não há provedor de IA configurado, roda o `ExtratorDeEnsaio`: ele lê os trechos de
texto legível do próprio arquivo, sem chamar serviço nenhum. Não é um extrator de verdade e
não finge ser — PDF com texto comprimido não devolve nada legível ali. O que ele garante é
ser **determinístico**, que é o que um teste de fila precisa, e é o que permite clonar o
repositório e ver o pipeline inteiro rodar sem chave de API.
A confiança que ele devolve é a proporção do arquivo que saiu como texto legível. É a medida
honesta do que ele conseguiu ler — e é ela que faz PDF comprimido cair na revisão
manual em vez de passar como extraído.
### A régua de quando escalar para revisão
O limiar de confiança é **configuração**, não regra de domínio. Quem opera aperta a régua
quando a extração erra demais e afrouxa quando a fila de revisão cresce mais do que dá para
atender. O padrão de 0,80 deixa passar o boleto cuja linha digitável fecha e cujo CNPJ ficou
ambíguo, e barra tudo que dependa de valor achado no texto solto.
O encaminhamento acontece no **mesmo método que grava** o resultado da extração, e não num
passo seguinte. Em dois passos existiria um instante com o documento extraído, confiança
baixa e ninguém tendo marcado a revisão — e um processo que caísse nesse instante deixaria o
A comparação é `<` e não com o limiar em 1,00, o sinal errado mandaria para a revisão
também o documento que se confere inteiro, e não existe leitura melhor do que essa.
### A fila é por gravidade, não por ordem de chegada
`GET /documentos/revisao` devolve do menos confiável para o mais. O boleto cujo valor
impresso não bate com o código de barras precisa ser visto antes do que só tem o CNPJ
E ela não pagina por marcador como o extrato. A diferença não é descuido: extrato cresce para
configurado, o que falta não é mais uma página — é gente, ou uma régua mais solta.
A lista também não devolve o conteúdo extraído nem os valores dos campos, só os motivos e a
confiança. Ela fica aberta numa tela o dia inteiro, e valor de boleto e CNPJ não precisam
estar ali: quem for revisar abre o documento.
### A correção fica ao lado do valor lido, nunca no lugar dele
`ValorLido` não muda nunca. Sobrescrever apagaria o único registro do que a máquina errou — e
é esse registro que responde depois em que campo a extração erra mais, que é a informação que
diz onde vale a pena melhorar o extrator.
Todo consumidor lê `ValorFinal`, que é o corrigido quando existe e o lido quando não. Quem
lesse `ValorLido` direto pagaria o valor errado justamente nos documentos que passaram pela
revisão — os que mais precisavam de cuidado.
**A correção passa pela mesma conferência da leitura automática.** Ela é a única porta por
onde um valor entra sem ter passado pelo dígito verificador: sem conferir aqui, corrigir a
linha digitável para qualquer coisa fecharia o documento e o pagamento cobraria o que foi
digitado. A revisão existe para consertar o que a máquina errou, não para contornar a
Corrigir um campo que a leitura **não** produziu é recusado. Isso não é corrigir, é inventar
um campo sem nada dizendo de onde ele veio — e o caminho certo nesse caso é o
Confirmar sem corrigir nada é um resultado, e o mais comum: "olhei e está certo". Exigir uma
correção para poder confirmar levaria quem revisa a inventar uma.
### O boleto vira um débito na conta
A chave de idempotência é **derivada do documento**, e não pedida a quem chama. Pedir uma
chave aqui daria ao cliente a chance de mandar uma chave nova para o mesmo boleto — que é
exatamente o cobrar duas vezes que a chave existe para impedir. Repetir o pedido devolve 200
com `novo: false` e o mesmo `lancamentoId`.
Ela nasceu derivada do hash do arquivo e **não coube**: `documento:` mais os 64 caracteres de
um SHA-256 passa do teto de 64 da chave do ledger, e o pagamento morria na validação da
movimentação. Sair do id não perde força nenhuma, porque o índice único em `(ContaId, Hash)`
garante que o mesmo conteúdo nunca vira dois documentos na mesma conta: o id já é uma função
do conteúdo, dentro da conta. Hoje há teste afirmando que a chave cabe no limite.
**A ordem das duas operações importa, e a conferência antes delas também.** O débito vem
antes de marcar como pago: na ordem inversa, um débito recusado por saldo deixaria o
documento dizendo que foi pago sem dinheiro nenhum ter saído. E o estado é conferido antes de
qualquer coisa que mova dinheiro — sem essa conferência, um documento esperando revisão era
**cobrado** e só então a transição recusava: o dinheiro saía da conta e o documento continuava
na fila. Foi um teste de integração que encontrou isso, porque ele confere o saldo depois da
recusa e não só o código de status.
As duas gravações não cabem numa transação só, porque a movimentação abre e confirma a dela —
e isso é proposital: é ela que segura a trava da conta, e mantê-la enquanto o documento é
atualizado a estenderia sem motivo. O que fecha a brecha é a chave derivada: um processo que
morra entre o débito e a marcação deixa o documento em `Extraido`, e o pedido repetido
reencontra o mesmo lançamento e conclui a marcação.
Conta bloqueada **recebe** documento e não **paga**: receber um boleto não move dinheiro.
### A pasta dos documentos precisa ser caminho absoluto
Isto não é preciosismo de configuração. A API e o worker são processos separados com pastas
de trabalho diferentes: com `./dados/documentos`, a API resolve contra a pasta dela e o worker
contra a pasta dele, e o arquivo que uma grava a outra não acha.
Foi exatamente o que aconteceu na primeira subida dos dois juntos — a extração falhou três
vezes seguidas com `FileNotFoundException` e o documento caiu na dead-letter. Nenhum teste
pegou, porque a suíte de integração roda um processo só e usa uma pasta temporária absoluta.
Hoje o armazenamento recusa caminho relativo na subida, com a mensagem dizendo por quê.
### A estrutura confere o modelo, e não o contrário
Este é o ponto da feature, e vale explicitar porque é contraintuitivo.
Um modelo de visão devolve a própria confiança junto com a leitura. Essa confiança é uma
**opinião**: ele diz 0,97 tendo lido `8` onde estava `3`, porque não tem como saber que errou.
Aceitar esse número como régua de "precisa de olho humano?" é delegar a decisão a quem não tem
A linha digitável de um boleto tem **quatro dígitos verificadores** — um por campo, em módulo
10, e um geral sobre o código de barras, em módulo 11. Se os quatro fecham em 47 algarismos, a
leitura errada teria que ter acertado quatro contas por acaso. Então:
- campo que sai de estrutura conferida vale **1,00**, e a opinião do modelo sobre si mesmo não
- campo achado por formato no texto solto vale **0,50**, porque ninguém confirma que o número
achado é o campo procurado: `R$ 45,00` pode ser o valor do boleto ou a multa impressa ao lado.
Por isso o documento guarda **duas** confianças, e não uma. `Confianca` é a da estrutura e é ela
diferentes na hora de revisar: uma diz se o problema foi *ler o arquivo*, a outra diz se o que
foi lido *é um boleto*. Com um número só, um PDF ilegível e um cartaz perfeitamente legível
chegariam na fila com a mesma cara.
### A linha digitável é uma reordenação do código de barras
Os campos não estão onde a intuição coloca. O valor mora nas posições 38 a 47 da linha
digitável e nas posições 10 a 19 do código de barras, porque a linha digitável embaralha o
código para que os campos livres fiquem em blocos de tamanho digitável, com os dígitos de
Remontar o código de barras é o que permite conferir o dígito geral, que só existe lá. O teste
compara a remontagem com o código de barras publicado pela FEBRABAN para o exemplo dela.
A varredura procura **janelas de 47 algarismos**, e não um padrão pontuado: o texto vem de
leitura de imagem, e o ponto que o banco imprime pode não ter sobrevivido. Exigir a pontuação
recusaria a maioria das leituras boas. O que sustenta a varredura é o verificador — janela
O CNPJ **não** aceita esse tratamento. Ele tem dois dígitos de conferência, não quatro, e uma
janela em cento e vinte fecha por acaso: numa página de nota fiscal isso produz vários CNPJ
### O fator de vencimento acabou em 2025
O vencimento vem gravado como uma contagem de dias em quatro algarismos. Quatro algarismos dão
9000 datas contando de 1000, e o padrão nasceu em 1997 sem pensar no que aconteceria quando
acabassem. Acabaram: o fator 9999 caiu em **21/02/2025**, e a FEBRABAN determinou que no dia
Isso significa que **o mesmo fator descreve duas datas**. Fator 1000 é 03/07/2000 no ciclo
antigo e 22/02/2025 no novo. Ler sem desambiguar devolveria vencimento de vinte e cinco anos
atrás para um boleto emitido este mês — e boleto vencido não é boleto pagável: a diferença
decide se o sistema cobra multa, recusa o pagamento ou paga na data.
A desambiguação usa a única pista que existe: qual das duas leituras é crível para quem está
lendo **agora**. Não há resposta independente da data de leitura, e o teste afirma isso — o
mesmo fator 6000 resolve para 2014 se lido em 2015 e para 2038 se lido em 2036.
Quando nenhuma das duas é crível, o fator sai marcado como ambíguo e a confiança cai para 0,40.
O acerto silencioso é o que produz boleto pago na data errada.
### A confiança do documento é a menor, nunca a média
Média deixa um campo ilegível passar escondido atrás de três campos perfeitos — e o ilegível
pode ser justamente o valor. Com a média, um boleto cuja linha e vencimento valem 1,00 e cujo
valor divergiu (0,20) fecharia em 0,73 e passaria por qualquer limiar razoável. Com o mínimo,
fecha em 0,20 e vai para a mão de alguém.
O CNPJ fica **fora** dessa conta. Ele importa para o registro e para conferir a quem se está
pagando, mas não é ele que o banco usa para cobrar: exigi-lo mandaria para a revisão todo
boleto legível cujo emissor não imprimiu o CNPJ em posição reconhecível.
### O valor impresso é conferido contra o código de barras
Boleto adulterado tem uma assinatura específica: o valor impresso na folha não é o do código de
barras. A vítima lê o valor certo e o banco cobra o do código.
Quando o texto tem valores e **nenhum** deles é o da estrutura, a confiança do valor cai para
0,20 — abaixo de qualquer limiar razoável. O valor gravado continua sendo o do código de
barras, que é o que o banco cobraria.
A regra é "nenhum bate", e não "algum difere": todo boleto imprime multa, juros e desconto ao
lado do total, e a regra mais estrita acusaria praticamente todos.
### Conta de concessionária é recusada dizendo o que é
Conta de luz, água e tributo tem 48 algarismos e outro padrão inteiro — outra posição de valor,
outro verificador, e o vencimento nem sempre está lá. Um leitor que aceitasse os dois e errasse
a escolha pagaria o valor lido da posição errada. Recusar dizendo o que é vale mais do que
### Os campos ficam numa tabela filha
Três motivos concretos: o conjunto de campos cresce, e coluna nova por campo faria a tabela
exige uma linha com as duas coisas. `ValorLido` nunca muda: sem isso não há como medir depois em
que campos a extração erra, que é a informação que diz onde vale a pena melhorar.
### O CNPJ alfanumérico
algarismo, porque são resultado de um módulo 11. A conta é a mesma, com cada caractere valendo o
código ASCII menos 48 — o que faz `'0'` valer 0 e `'A'` valer 17, mantendo os CNPJ antigos com o
mesmo dígito que sempre tiveram. O teste usa o exemplo que a Receita publicou,
Sequência repetida é recusada de propósito: ela passa na conta dos verificadores e não existe na
Receita — e é exatamente o que um modelo devolve quando lê um campo em branco.
## Idempotência
Toda operação financeira exige `Idempotency-Key`. A chave fica gravada na linha do ledger, e
é por ela que um reenvio encontra o lançamento que já existe em vez de criar um segundo.
A conferência de reenvio acontece **depois** de pegar a trava, e não antes. Antes dela, cinco
requisições com a mesma chave passariam juntas pela consulta, as cinco se achariam a
primeira, e o índice único recusaria quatro — com uma delas já tendo movido o saldo, e as
outras quatro devolvendo erro em vez do resultado correto. Tem teste disparando cinco
reenvios ao mesmo tempo: todos respondem sucesso, e a conta é creditada uma vez só.
A chave vale **por conta**, não globalmente: dois clientes diferentes podem legitimamente
mandar a mesma chave para contas diferentes.
Mesma chave com valor ou tipo diferente não é reenvio — é chave reaproveitada por engano, e
devolver o lançamento antigo confirmaria uma operação que ninguém pediu. Isso é 409.
## Decisões e trade-offs
### Dinheiro é um tipo, não um `decimal`
`decimal` e nunca `double`: ponto flutuante binário não representa 0,10 exatamente, e num
ledger o erro não se dilui — ele se acumula lançamento a lançamento até o saldo divergir da
Mas `decimal` solto ainda aceita valor negativo e três casas. O tipo `Dinheiro` recusa os
dois, e a própria subtração recusa resultado negativo. O efeito é que **nenhum caminho de
código consegue produzir um saldo negativo**, nem um caso de uso futuro que esqueça de
conferir antes — não há cheque especial neste sistema, e a garantia não depende de ninguém
Valor com mais de duas casas é recusado em vez de arredondado. Quem manda 10,999 acha que
### Valor sem sinal, sentido no tipo
Permitir crédito negativo criaria dois jeitos de escrever um débito, e um relatório que
somasse por tipo daria dois resultados diferentes. O que diz se o dinheiro entra ou sai é o
### Número de conta com dígito verificador
Número de conta é digitado à mão numa transferência, e um dígito trocado sem verificação
acha outra conta que existe e manda dinheiro para o desconhecido certo. O verificador é
módulo 11 com pesos crescentes — peso fixo pegaria o dígito trocado, mas não a transposição
de dois vizinhos, que é o segundo erro de digitação mais comum. Há teste para os dois casos,
varrendo todas as adulterações de um dígito.
A parte sequencial vem de uma sequência do banco, não da aplicação: dois processos gerando
número ao mesmo tempo gerariam o mesmo, e o índice único só avisaria depois de um cliente já
### A transação é explícita no caso de uso
Não está escondida atrás de um `Salvar` do repositório. Neste sistema a transação é regra de
negócio — transferência debita uma conta e credita outra, e ou as duas linhas entram ou
nenhuma entra. Um repositório que salvasse sozinho tiraria de quem lê o caso de uso a
informação de onde a transação começa e termina. E a trava depende disso: ela vale até o
commit, então quem abre a transação define até quando a linha fica segura.
### Dois trechos de SQL escrito à mão
O resto passa pelo EF, parametrizado. Duas exceções, as duas por imposição do SQL Server:
- **`UPDLOCK`** é uma dica de tabela e não existe no LINQ. O parâmetro entra pela
interpolação do `FromSql`, que o EF transforma em parâmetro de verdade — não há
concatenação com valor vindo de fora. As colunas são listadas uma a uma de propósito: com
`SELECT *`, uma coluna nova no modelo que ainda não existisse na tabela passaria
despercebida até a primeira leitura em produção.
- **`NEXT VALUE FOR`** é proibido dentro de subconsulta, e `SqlQuery` embrulha o texto numa
para poder compor LINQ em cima. Custou um 500 até eu descobrir. A saída foi um comando
cru, com a transação corrente amarrada à mão — sem isso o número sairia mesmo que a
abertura da conta fosse desfeita, e sequência não volta atrás.
### Abrir conta não exige chave de idempotência
Abertura não move dinheiro, e duas aberturas repetidas dão duas contas vazias — chato, e não
um prejuízo. Exigir chave ali seria cerimônia sem risco por trás.
### A validação de borda repete o domínio de propósito
Na borda o objetivo é dizer ao cliente qual campo está errado e por quê, num formato que ele
mostra na tela. No domínio é impedir que o lançamento exista, venha de onde vier.
## Segurança
- Nenhum valor monetário como `double`. O tipo `Dinheiro` é a única porta de entrada, e ele
recusa negativo e mais de duas casas decimais.
- Toda operação financeira exige `Idempotency-Key`, e a chave fica gravada.
- Toda operação financeira exige `X-Operador`, gravado em cada lançamento — quem fez e
quando ficam no ledger, não só no log.
- Ledger e trilha de estados são append-only: não existe caminho de alteração nem de
exclusão, e a chave estrangeira é `Restrict` — conta encerrada continua tendo extrato.
- Bloqueio barra crédito e débito, inclusive transferência entrando. Conta sob investigação
- Mudança de estado exige motivo e operador, e grava os dois. Bloqueio sem motivo não se
- Saldo insuficiente é 409 e não 400: o pedido está bem formado, o que impede é o estado da
- Toda entrada validada no servidor com FluentValidation, e de novo no agregado.
- Documento financeiro é aceito por **magic bytes**, em lista fechada, e nunca por extensão
ou `Content-Type`. Upload é o vetor de ataque mais comum da feature.
- Os bytes do documento ficam fora do webroot, com o caminho derivado do hash: nada do que
quem enviou escolheu entra no caminho de gravação.
- O conteúdo extraído nunca vai para log, e a coluna de erro grava o tipo da exceção, não a
mensagem dela. A observação que explica a confiança de um campo também não carrega o valor
dele — é o tipo de texto que acaba em tela de suporte. Há teste afirmando as duas coisas.
- Valor impresso que não bate com o código de barras derruba a confiança a 0,20 em vez de
escolher um dos dois: é a assinatura do boleto adulterado, e não se resolve com heurística.
- A correção humana passa pela mesma conferência da leitura automática. É a única porta por
onde um valor entra sem ter passado pelo dígito verificador.
- O estado do documento é conferido **antes** de qualquer coisa que mova dinheiro, e não só na
- A chave de idempotência do pagamento é derivada do documento, e não pedida a quem chama:
pedi-la daria ao cliente a chance de mandar uma chave nova para o mesmo boleto.
- Segredos em `.env`, fora do git, com `.env.example` versionado.
- A documentação navegável (`/docs`) só sobe em desenvolvimento.
- O extrato não devolve a chave de idempotência do lançamento: ela é apresentada por quem
movimenta e não faz parte do que o cliente precisa ver.
- O registro de requisição fica por fora do tratador de erros, para enxergar o status final:
por dentro, uma conta inexistente apareceria no log como 500 com pilha inteira em vez do
## O que ainda não está aqui
- **Autenticação e papéis.** É a maior lacuna: a tela de entrada pede o id da conta e
pronto, e as APIs aceitam qualquer chamada. Enquanto não existirem, `X-Operador` é um substituto explícito —
ele identifica quem diz ser, e ninguém confere.
- **Estorno.** O ledger já suporta (é uma linha em sentido contrário), mas não há rota.
- **Reconciliação em lote.** Hoje a conferência é conta a conta, sob demanda. Uma varredura
periódica de toda a base é outro problema — precisa de janela, de paginação e de um lugar
- **Um extrator de verdade.** O `ExtratorDeEnsaio` lê só texto ASCII solto no arquivo: PDF com
texto comprimido e foto de boleto não devolvem nada legível. A porta `IExtratorDeDocumento`
está pronta para um provedor de OCR ou de visão atrás dela, com a chave em variável de
- **A rota que baixa o documento.** Os bytes estão fora do webroot justamente para que o único
caminho de leitura seja uma rota, e é onde a autorização vai morar.
- **Conta de concessionária** (48 algarismos). Recusada explicitamente hoje, com mensagem
dizendo o que é — o padrão é outro e merece o próprio leitor.
- **Limite por IP nas rotas de movimentação.**
- **Filtro do extrato por tipo, valor ou origem.** Hoje o recorte é só por período.
- **Extrato em arquivo** (CSV, PDF). Hoje sai só como JSON, pela rota.
ponta a ponta com as duas APIs no ar, mas isso é conferência manual, não suíte.
- **Responsividade em telas pequenas.** A tabela do extrato rola na horizontal e resolve,
mas não é um layout pensado para celular.
- Backup do banco: ainda não documentado.

=====REPO Pollock-7dobras=====
DESC: Teste de pollock 7 dobras para personais e ou profissionais da saude

=====REPO portfolio=====
DESC: Meu site de portfólio — Next.js + TypeScript, escuro e dev-focused, com os projetos puxados da API do GitHub
# Portfólio — Felipe Pereira
Meu site de portfólio: uma vitrine dos projetos e da carreira, pensada para um
recrutador entender quem eu sou em menos de dois minutos. O próprio site é uma
amostra do trabalho: composto como um livro-razão, em papel, tinta e caneta
## Stack
- **Next.js (App Router) + TypeScript** estrito, deploy na Vercel
- **Archivo** (variável, com eixo de largura) e **IBM Plex Mono** via
`next/font/google`, baixadas no build e servidas pelo próprio site
- Nenhuma biblioteca de componentes: setas e marcadores são tipografia
## Como rodar
## Editando o conteúdo
Tudo que é seu vive em `src/config/portfolio.ts`:
bio, experiência, números do topo, projetos em destaque (com título e descrição
próprios), o índice de outros repositórios, projetos sem repositório público
(cliente ou pessoal), stack e formação. Nenhum texto fica preso em componente.
## Decisões
**Sem banco, dados do GitHub no servidor.** Os projetos são buscados da API do
não autenticado. Se a API falhar, a página não quebra — cai para os destaques
**Livro-razão em vez de cards.** Nada de grade de cards com brilho: cada seção
é uma folha com régua cheia no topo, rótulo numerado à esquerda e conteúdo à
direita. A régua dupla fecha um bloco (como o total de um balanço), a margem
vermelha corre pela esquerda e a foto é impressa em preto e branco no papel. Dois
entra num índice compacto que abre com ``, sem JavaScript.
## Estado
- [x] Bootstrap: Next + TS + Tailwind v4, fontes, tema escuro/ciano, config
- [x] Projetos: busca do GitHub (cache + fallback) e o grid de cards
- [x] Acabamento: imagem OG, sitemap/robots, passe de acessibilidade e Lighthouse

=====REPO ProjetoPython=====
DESC: Projeto de Analise de Dados

=====REPO Sistema-de-Hospedagem-.NET=====
DESC: C#
# Sistema-de-Hospedagem-.NET

=====REPO Sistema-Estacionamento-em-CSharp=====
DESC: Construindo um Sistema para um Estacionamento com C# , desafio trilha rede

=====REPO Sistema_Autenticacao=====
DESC:
# Sistema de Autenticação (JWT)
Autenticação completa do jeito que se faz em produção: cadastro, login, refresh
foco aqui não foi a quantidade de endpoints, e sim acertar as partes que costumam
sair erradas: rotação de refresh com detecção de reuso, proteção a brute force e
## Stack
- **Node + TypeScript** (ESM, modo estrito)
- **Fastify 5** — erro centralizado, preHandlers para auth/RBAC
- **Prisma 6 + PostgreSQL 16** — só o que é durável (o usuário)
- **zod** na validação e como fonte do OpenAPI
- **Vitest** com `app.inject` para os testes de integração
- **OpenAPI / Swagger UI** em `/docs`
## Endpoints
## Como rodar
A API sobe em ` A documentação interativa fica em
log do servidor, então dá para seguir o fluxo na mão.
### Testes
Integração de verdade: batem em Postgres (`auth_test`) e Redis reais, subidos
pelo `docker-compose`. **Precisam dos containers de pé** — sem eles o setup
falha logo no começo. Entre cada teste, a tabela de usuários é truncada e o
## A decisão pedida: refresh token em cookie HttpOnly vs header
por JavaScript**, então mesmo com um XSS o atacante não lê o refresh.
memória (não em storage persistente). A janela de dano é pequena e ele não
renova sozinho — quem renova é o refresh, que está protegido.
cross-site) e restringindo o path a `/v1/auth` (ele nem viaja nas chamadas
normais da API). Num cenário que exija CORS cross-site, eu acrescentaria um
Por que **não** o refresh no corpo/header: é mais simples para clientes não-browser
(mobile, CLI), mas num SPA isso obriga a guardar o refresh em storage acessível por
JS — exatamente o que queremos evitar para a credencial longeva. Para um cliente
puramente não-browser, onde não há DOM nem XSS, o transporte por header seria
## Como os tokens funcionam
vazamento), revogo a **família inteira** do usuário — derruba todas as sessões.
## Proteção a brute force
1. **Lockout progressivo** no Redis, por e-mail: 5 falhas bloqueiam por 1min, e cada
novo bloqueio **dobra** a janela. Some quando o login dá certo.
2. **Rate limit por rota** (`@fastify/rate-limit`), como teto adicional por IP.
A resposta de credencial inválida é **genérica e igual** para e-mail inexistente e
## Estrutura
## Segurança — checklist
- **Validação no servidor** com zod em toda entrada.
- **Refresh revogável e rotacionado**, com detecção de reuso.
- **Cabeçalhos de segurança** com helmet (CSP afrouxada só no `/docs`).
- **Zero SQL concatenado** — Prisma parametriza tudo.
## Backup
O que precisa de backup é o Postgres (os usuários). O Redis guarda só estado
Em produção eu rodaria isso num cron diário com retenção e cópia para storage
externo. Se o estado do Redis passar a importar (ex.: sessões longas), eu ligaria

=====REPO Sistema_Cache=====
DESC: Biblioteca de cache com LRU, LFU e TTL trocáveis, duas camadas e proteção contra stampede — Python, FastAPI, Redis
# Sistema de Cache
Biblioteca de cache escrita do zero: políticas de evicção trocáveis, duas
camadas com invalidação coerente e proteção contra *cache stampede*. A ideia é
**entender o mecanismo** — não plugar um Redis e seguir a vida.
Uma API em FastAPI acompanha a biblioteca para mostrar as duas estratégias
(cache-aside e write-through) funcionando sobre um "banco" lento de propósito.
## Stack
- **pytest** para os testes, **ruff** e **mypy** (modo estrito) para o resto
## Como rodar
## Vendo o cache trabalhar
Trocar a política é uma variável de ambiente:
## As políticas — e quando cada uma ganha
**Onde o LRU perde.** Uma varredura — um relatório que lê dez mil registros uma
única vez — expulsa todo o conteúdo popular do cache. O LRU não distingue "usei
agora porque importa" de "usei agora por acaso".
**Onde o LFU perde.** Um item que foi campeão no mês passado acumula frequência
alta e **não sai mais**, mesmo sem ninguém acessá-lo hoje. É o problema da
poluição por histórico: sem envelhecimento do contador, o LFU fica preso ao
implementação é a clássica, de propósito, para o efeito ficar visível.)
**Onde o TTL perde.** Ele não olha popularidade nenhuma. Se nada venceu, cai
para FIFO e pode descartar justamente o item mais requisitado.
### Sobre a implementação do LFU
A versão ingênua varre o cache atrás do menor contador — O(n) a cada evicção.
Aqui há **baldes por frequência** mais o rastreio da frequência mínima, o que
deixa toda operação em O(1). O desempate entre chaves de mesma frequência é o
LRU: entre os igualmente impopulares, sai o mais antigo.
O erro clássico está em não atualizar a frequência mínima quando um balde
esvazia — o cache passa a escolher a vítima errada, silenciosamente. Há um teste
## Decisões
**A política não guarda valores.** Ela só mantém a ordem/frequência e responde
"quem sai agora". O armazenamento é do cache. É isso que permite trocar LRU por
LFU sem tocar numa linha do cache.
**O TTL é preguiçoso.** Uma entrada vencida continua ocupando espaço até ser
lida ou virar vítima. Varrer o cache atrás de vencidos custa mais do que vale — e
a política de TTL já prefere descartá-los. Quem quiser pagar a limpeza fora da
**Duas camadas, uma verdade.** L1 na memória do processo, L2 no Redis. O
problema difícil não é ler — é **invalidar**: cada processo tem o próprio L1, e
apagar do Redis não derruba a cópia local dos outros. A invalidação viaja por um
**Single-flight, não lock.** Sob avalanche, as chamadas concorrentes
**compartilham a mesma tarefa** em vez de entrar em fila. Com lock, cada uma
caso comum não deve esperar por trava. Mas o L2 precisa estar **dentro** do
single-flight — senão mil requisições simultâneas fariam mil consultas ao Redis
antes de uma só ir ao banco. Protegeríamos a origem e afogaríamos o cache. Isto
não é teoria: o teste de stampede pegou exatamente esse bug, com o pool de
conexões estourando, e o desenho mudou por causa dele.
**Write-through grava na origem primeiro.** Se a persistência falhar, o cache
não fica com um valor que o banco nunca aceitou — a garantia que separa esta
**JSON, não pickle.** Os valores no Redis são legíveis no `redis-cli` e não
carregam o risco de desserializar objeto arbitrário.
**Tags são conjuntos no Redis.** `tag:` lista as chaves do grupo, então
invalidar por tag não exige varrer o keyspace — o `KEYS` é justamente o que não
## Métricas
`GET /cache/metricas` devolve acertos, erros, taxa de acerto, evicções,
expirações, invalidações e **acertos por camada** — este último mostra se o L1
está fazendo o trabalho dele ou se todo acerto está custando uma ida ao Redis.
## Testes
## O que fica de fora
- **Lock distribuído**: o single-flight aqui é por processo. Com várias
instâncias, cada uma faz uma ida à origem — melhor que mil, mas não uma só.
Um lock no Redis (`SET NX` com dono e expiração) resolveria.
- **Serialização de objetos ricos**: só o que vira JSON.
- **Envelhecimento no LFU** (*aging* / TinyLFU) e **evicção por memória** (hoje
o limite é por quantidade de itens, não por bytes).
- **Refresh-ahead**: renovar a chave popular antes de expirar, em vez de esperar

=====REPO Sistema_Filas=====
DESC:
# Sistema de Filas (job queue)
Uma fila de jobs escrita do zero sobre Redis — o objetivo foi **entender o
mecanismo**, não plugar uma lib pronta. Enfileiramento com prioridade, workers
concorrentes, retry com backoff, dead-letter, jobs agendados e recuperação de
## Stack
- **Node + TypeScript** (ESM, modo estrito)
- **Scripts Lua** para atomicidade (é como as libs sérias garantem que dois
## Como funciona (o desenho no Redis)
**Toda operação é um script Lua atômico**: enfileirar, reservar (`ZPOPMIN` →
processando), promover (agendados vencidos → prontos), completar, falhar
(reagenda com backoff ou manda pra DLQ) e recuperar (lease vencido → volta pra
fila). Isso garante que dois workers nunca reservem o mesmo job e que nada fique
### Ciclo de um job
## Semântica
**At-least-once com visibility timeout**, igual a filas gerenciadas (SQS):
- O enfileiramento é **idempotente por chave** — a mesma `idempotencia` nunca
- A reserva é atômica, então em operação normal um job não roda em duplicidade.
- Mas se um worker **cai** com o job em mãos, o lease expira e o job é
reprocessado — pode rodar de novo. Por isso, **handlers idealmente
idempotentes** (a fila garante a entrega, o efeito colateral é com você).
## Como rodar
### Usando como biblioteca
### CLI de observabilidade
## Essa implementação vs BullMQ vs SQS
A pergunta certa não é "qual é melhor", é "o que o projeto precisa".
**Esta implementação caseira** existe para _aprender_. Ela tem o essencial —
prioridade, retry com backoff, DLQ, delayed, idempotência, recuperação de lease
— e mostra que a mágica é ZSET + scripts Lua. **Em produção eu não usaria**: falta
o que uma lib madura já resolveu (rate limiting, jobs repetíveis via cron,
métricas, painel pronto, testes de anos em produção, tratamento de mil edge
**BullMQ** — se o stack é Node + Redis, é a escolha de produção. Por baixo faz
exatamente o que fiz aqui (Redis + Lua para atomicidade), mas com muito mais:
grupos, rate limiting, repeatable jobs, flows (dependências entre jobs),
eventos, e o Bull Board de dashboard. Escolho quando já tenho Redis e quero
controle fino sobre a fila dentro da aplicação.
**Amazon SQS** — quando eu **não quero gerenciar infraestrutura**. É totalmente
gerenciado, escala sem eu pensar, é durável e multi-linguagem. O custo: menos
menor), latência de rede a cada operação, e você paga por requisição. Escolho em
ambientes serverless/AWS, quando a fila cruza serviços/times, ou quando "não ter
um Redis pra cuidar" vale mais que os recursos extras.
## Qualidade
- **Atomicidade** via Lua — sem race entre workers, sem comando montado por
- **Config em `.env`** (`REDIS_URL`), com `.env.example` versionado.
- **Testes** cobrindo idempotência, prioridade, delayed, retry com backoff, ida
para a DLQ, concorrência e recuperação por lease expirado.
## Estrutura

=====REPO Sistema_Notificacoes=====
DESC: Servico de notificacoes multicanal (in-app, email, webhook) com preferencias, entrega assincrona e digest. Node + TypeScript + Fastify + Kysely + Redis.
# Sistema de Notificações
Serviço de notificações multicanal — **in-app, e-mail e webhook** — com
preferências por usuário, entrega assíncrona e agrupamento. Uma notificação vira
## Stack
- **Node + TypeScript** (ESM, modo estrito) + **Fastify**
- **PostgreSQL** com **Kysely** (SQL tipado, sem ORM)
- **Redis** para a fila de entrega e o pub/sub do tempo real
- **Vitest** para os testes (integração contra o Postgres)
## Como rodar
O `docker compose up` cria o banco `notificacoes_teste` junto com o de trabalho.
Os testes rodam contra ele, para nunca tocar nos dados de desenvolvimento.
## Decisões
**Kysely em vez de ORM.** As queries que importam aqui — roteamento por
preferência, buffer do digest — valem mais explícitas que escondidas atrás de um
ORM. O esquema tipado (`src/db/esquema.ts`) é a fonte única das tabelas: mudar
uma coluna ali faz o compilador cobrar o ajuste em toda query.
**A config falha na subida.** Falta de `DATABASE_URL` ou `REDIS_URL` derruba o
processo no boot, não na primeira requisição. Errar cedo é mais barato.
**Idempotência no banco, não na aplicação.** `UNIQUE (usuario_id,
chave_idempotencia)` na tabela de notificações: a mesma chave nunca gera duas
notificações, mesmo sob duas chamadas simultâneas. A regra vive onde a corrida
**A fila é reaproveitada, não plugada.** A entrega assíncrona monta sobre o
ZSET + scripts Lua atômicos, com retry+backoff, DLQ e delayed jobs. Não plugo
BullMQ: o retry por canal e a dead-letter já vêm desse núcleo. Cada canal de uma
notificação vira um job independente, então o e-mail pode falhar e re-tentar sem
`CanalInApp`, `CanalEmail` e `CanalWebhook` o implementam, e um `RegistroDeCanais`
mapeia nome → canal. O worker de entrega nunca conhece as implementações — pede
**Permanente vs temporária decide o retry.** O canal lança `FalhaDeEntrega` com
um `4xx` é permanente (insistir num payload inválido só repete o erro, então o
job completa e a entrega fica como falha). O transporte de e-mail e o cliente
HTTP são injetados, então os testes exercitam retry e assinatura HMAC sem rede.
**Preferência tem padrão explícito.** Quando o usuário nunca configurou um
par (tipo, canal), a regra é escrita, não implícita: in-app e e-mail entram por
padrão, webhook é opt-in (exige um endpoint, não faz sentido ligar sozinho).
Ausência de registro não pode virar comportamento acidental. O roteamento parte
desse padrão e sobrepõe as escolhas do usuário — opt-in liga, opt-out desliga.
**Fallback à prova de opt-out.** Se o usuário desligou todos os canais para um
tipo, a notificação ainda cai no in-app. Uma notificação não some em silêncio só
**In-app em tempo real por SSE + Redis pub/sub.** O canal in-app grava a
assina esse canal e empurra um evento a cada notificação nova. SSE em vez de
WebSocket porque o fluxo é só servidor→cliente. Cada stream usa uma conexão
Redis dedicada (o `SUBSCRIBE` bloqueia o socket) e a fecha quando o cliente
**Marcar como lida é idempotente.** O `UPDATE ... WHERE lida_em IS NULL`
preserva o momento da primeira leitura: marcar de novo não reescreve a data, e a
condição também impede marcar item de outro usuário. O aviso em tempo real é
melhor-esforço: se o publicador falhar, a notificação já está gravada e aparece
**Digest agrupa e-mail, não in-app.** Quando o usuário configura digest para um
_delayed_ (que a fila já suporta) drena o buffer num resumo depois da janela. O
in-app segue em tempo real — o digest existe para não inundar a caixa de e-mail,
não para atrasar o badge. **50 notificações viram um resumo**, não 50 e-mails, e
o agendamento do dreno é idempotente por (usuário, canal): a segunda notificação
**Migração de um arquivo só.** Para este tamanho, `CREATE TABLE IF NOT EXISTS`
rodando na subida é mais honesto que uma ferramenta de migração com versões —
roda de novo sem quebrar e não esconde o esquema.
## Trade-offs conhecidos
- **O usuário vem de um header (`X-Usuario-Id`), não de sessão.** Este é um
Num deploy real ficaria atrás de um gateway que injeta a identidade.
- **O dreno do digest precisa de um worker rodando.** O job agendado só vira
resumo quando um worker consome a fila — o mesmo worker que entrega os outros
- **A contagem de não lidas é uma query, não um contador cacheado.** Para
## Estado
Construído em fatias, com um PR por fatia:
- [x] Bootstrap: Fastify, Kysely, Docker, migração, idempotência no esquema
- [x] Núcleo de fila (reaproveitado do Sistema de Filas) + idempotência de notificação
- [x] Canais plugáveis (in-app, e-mail, webhook) e o worker com retry por canal
- [x] Preferências (opt-in/opt-out) por tipo e canal, roteamento e fallback
- [x] Tempo real (SSE + Redis pub/sub) e marcação de lida/não lida
- [x] Digest/agrupamento (juntar num resumo em vez de inundar a caixa)

=====REPO Sistema_Upload_Arquivos=====
DESC:
# Serviço de Upload de Arquivos
Upload de arquivos seguro. O foco não foi guardar bytes — isso é fácil — e sim
fazer as partes que costumam virar buraco de segurança: validar o tipo pelos
**bytes reais** (não pela extensão nem pelo Content-Type), guardar com **nome
aleatório fora do webroot**, fazer streaming **sem carregar o arquivo em
memória**, e dar acesso temporário por **URL assinada**.
## Stack
- **Node + TypeScript** (ESM, modo estrito)
- **Fastify 5** + `@fastify/multipart` (upload em streaming)
- **Prisma 6 + PostgreSQL 16** (metadados)
- **Storage plugável**: filesystem local (dev) ou **S3/MinIO** (configurável)
- **`file-type`** para detecção por magic bytes, **`sharp`** para thumbnails
- **zod** na validação e como fonte do OpenAPI
- **OpenAPI / Swagger UI** em `/docs`
## Endpoints
A identidade do dono vem no header **`x-dono-id`** — assumo que um gateway de
autenticação à frente o coloca (auth de verdade é um projeto dedicado do
## Como rodar
A API sobe em ` com a documentação em
Por padrão o storage é **local** (`STORAGE_DIR`, fora de qualquer rota
estática). Para usar S3/MinIO, ajuste no `.env`: e as
variáveis `S3_*` (o MinIO do `docker-compose` já sobe com credenciais de dev).
### Testes
Integração de verdade: batem em Postgres (`upload_test`) e no filesystem. Entre
cada teste a tabela é truncada e o diretório de storage de teste é limpo.
## Segurança do upload — o ponto central (item 6 do checklist)
- **Tipo por magic bytes, não por extensão/Content-Type.** Leio só os primeiros
~4 KB do stream, detecto o tipo real com `file-type` e comparo com uma
allowlist. Um `.png` que na verdade é um ZIP (ou texto) é recusado com 415,
mesmo que a extensão e o `Content-Type` digam o contrário. Tem teste pra esse
- **Streaming, sem buffer.** O arquivo nunca é carregado inteiro em memória: leio
o cabeçalho pra validar e o resto segue direto pro storage. (Ler o cabeçalho
sem destruir o stream exigiu cuidado — `for await` com `break` destruiria o
resto, então leio via `read()` em modo paused.)
**nome original do cliente vira só metadado**, nunca toca o disco. Isso evita
- **Fora do webroot.** O storage local fica num diretório que **não é servido
estaticamente** — todo acesso passa por endpoint com checagem. O caminho ainda
é validado contra path traversal (defesa em profundidade).
## Outras decisões
- **Storage atrás de uma interface.** `salvar/ler/remover/existe` com duas
implementações (local e S3). O resto do código não sabe qual está ativa. O S3
- **URLs assinadas.** HMAC de `(id|expira)` com segredo do `.env`, comparação
timing-safe e checagem de validade. Funciona igual pro local e pro S3, e dá
acesso temporário sem precisar ser o dono.
- **Thumbnails best-effort.** Imagens ganham uma thumbnail webp (`sharp`). Se o
`sharp` não decodificar um arquivo estranho, o upload não falha — só fica sem
## Estrutura
## Segurança — checklist
- **Magic bytes + limite de tamanho + nome aleatório + fora do webroot** (acima).
- **Validação no servidor** com zod em toda entrada.
- **Permissão no download** (dono via header ou URL assinada com expiração).
- **Cabeçalhos de segurança** com helmet (CSP afrouxada só no `/docs`).
- **Zero SQL concatenado** — Prisma parametriza tudo.
## Backup
Backup é o Postgres (metadados) **e** o storage (os arquivos em si) — os dois
precisam ser salvos juntos, ou um aponta para o que o outro não tem.
Com S3/MinIO, o backup do storage é o do próprio bucket (versionamento +
replicação). Em produção eu rodaria os dois num cron diário, com retenção e

=====REPO Skill=====
DESC: Skill de avaliacao de mudanca em sistema de LLM, no formato writing-great-skills
# avaliar-llm
A skill that answers a single question: **did the prompt change make things better, worse, or is the difference within the noise?**
Written in the format of the *writing-great-skills* guide by Matt Pocock.
## Install
## Why a skill, and not a prompt
The guide puts it this way: **the purpose of a skill is to remove nondeterminism from a stochastic system.** The core virtue is predictability — the agent follows the same process every time.
LLM evaluation is where the lack of that predictability costs the most. Asking an agent with no process "is this prompt better?" produces, on every run, a different set of cases, a different metric and a verdict built to please. None of those runs is comparable to the previous one — which is exactly what an evaluation needs to be.
The skill fixes the process and, more importantly, **closes the easy exits**:
None of these five is a matter of style. They are the five common ways to produce a number that looks rigorous and isn't.
## The invocation decision
**User-invoked.** `SKILL.md` has `name` in the frontmatter and no `description` — the model doesn't see it and won't trigger it on its own. Only you invoke it, by name.
**Every run spends real money.** N cases × M variants × judge calls. A skill that fires on its own because someone wrote "I think it improved" and burns through the budget is a defect, not a feature.
**Evaluating is a deliberate act**, tied to a decision — merge, ship, revert. It isn't an ambient capability the agent should offer in the middle of another task.
**The context cost disappears.** A model-invoked skill pays for its description in every conversation, forever. Here that cost is zero.
### What I considered and discarded
A second, tiny, model-invoked skill whose only job would be to say "it looks like you changed a prompt — worth running `/avaliar-llm`". It gains discoverability, which is the real weak point of user-invoked skills: a skill you forget exists is useless.
I discarded it for two reasons. The first is the context cost in every conversation, paid to save a reminder. The second is more decisive: a trigger like that is right when the prompt is in the diff, and wrong when the change was in chunking, in the model or in the temperature — which is half the cases. A reminder that only works half the time teaches you to ignore it.
**If you notice you forget to run it**, the fix is an alias in the PR workflow, not a skill.
### How to tell the choice is wrong
If you notice you run `/avaliar-llm` every time you touch a prompt, without exception, then discoverability has stopped being a problem and the automatic trigger becomes worth the context. At that point, add the `description` — it's one line.
## About the pruning
The guide says to hunt for no-ops: **every sentence that doesn't change the agent's behavior goes.** That was the cutting criterion for everything in `SKILL.md`.
Left out, for example: an explanation of what evaluation is, the history of LLM-as-judge, a justification for why measuring matters. None of that changes what the agent does in the next step.
And the long details went into the supporting files — `SKILL.md` keeps the process, and `REFERENCE.md` is only read when step 3 needs it. This is the guide's progressive disclosure: context paid at the moment of use, not before.
## Trade-offs accepted
**The judge is an LLM, and LLMs make mistakes.** That's why `REFERENCE.md` includes the bias table and tells you to hand-label 20 cases to measure agreement before trusting the judge. The skill doesn't hide that this step exists.
The default judge is **Haiku 4.5**, from a different family than the model usually being evaluated. This isn't about saving money: a model tends to prefer its own output, and using the same one on both sides measures that preference together with quality. When the judge and the variant coincide, the script warns you. Being cheaper is a consequence.
**The bootstrap assumes the cases are representative.** If the set doesn't cover a type of input, no confidence interval will warn you. That's why step 6 requires the "what this set does not cover" section — the limitation is declared by whoever writes it, not computed.
**The example is simulated, and says so all the time.** The scores in `exemplo/` come from a profile declared in `variantes.json`, not from a model — so the whole process can be exercised for free, with noise and regressions similar to real ones. Every run prints `ENSAIO SIMULADO` (simulated dry run), and the recorded response starts with the same notice. Deleting the `ensaio` block makes the same command call the real API.
**Model output can't be pinned down.** In current models `temperature` has been removed from the API. Run-to-run variance can't be avoided — only measured. That's why 3 repetitions is a floor, not a recommendation.
## Tests
18 tests, concentrated where a mistake is expensive: the statistics. A bug there doesn't visibly break anything — it produces a wrong conclusion that looks rigorous. The cases cover identical variants with noise (must come out as a tie), a real improvement, a real regression, a small set widening the interval, and reproducibility with the same seed.

=====REPO TreinamentoEst-gio-de-Dev-ES=====
DESC: Teste para o estagio na EnterScience
# Teste de estagio para Enter Science
Ola , me chamo Felipe , tenho 22 anos e sou aluno do Instituo federal campus barretos
Foi me passado um teste no qual cliente ES solicita que você crie uma aplicação web para a contratação de artistas para shows particulares. Crie uma página, onde há um campo de pesquisa, este campo de pesquisa deve buscar por artistas (bandas e cantores), o resultado deve exibir uma grade ou listagem para que o usuário possa escolher um dos resultados. Ao escolher um dos resultados, o usuário deve ser levado a um formulário, que colete informações sobre a contratação do artista selecionado, contendo os campos: Nome*, Artista Selecionado*, Cachê, Data do evento* e Endereço. A submissão do formulário deve ser registrada e uma tela de sucesso exibida. Caso queira, o usuário poderá repetir o processo e consultar as contratações submetidas anteriormente.
Para isso criei um site utilizando PHP , JS , CSS E HTML em uma APi do itunes ( onde tive auxilio de IA por nao saber ainda como utiliza-la 100%)
Tambem tentei usar banco de dados ( Firebase ) mas estava dando problema com o Login , ai tentei utilizar usuario fantasma mas tambem deu errado , ate utilizei o codigo que o firebase proprio me passou , mas como voces querem algo 100% autoral preferi seguir outro caminho onde nao foi o uso de de banco de dados
Tambem tive algumas duvidas em relacao aos comentarios e como foi a primeira vez que trabalhei utilizando comentarios nas linhas de codigo, tambem pedi auxilio a Ia para faze-lo devido a minha inexperiencia.
Mas vamos la! Utlizei o Xamp para fazer o site entao aqui vai as instrucoes:
1-baixe o xampp no seu computador ou notbook .
2-abra o xamp , de start no server "Apache".
3-baixe os 3 arquivos disponiveis aqui neste repositorio ("style.css , index.php , contratacoes.txt)
Lembre de desativar a traducao automatica da pagina.
4-Va no diretorio C: , depois abra a pasta xampp , depois abra a pasta HTDOCS e exclua o arquivo index.php base que vem nela.
5- Mova os 3 arquivos que voce baixou ("style.css" , "index.php" , "contratacoes.txt") para a pasta HTDOCS
6- abra seu navegador das sua preferencia e digite na aba de pesqusia "LocalHost/index.php".
