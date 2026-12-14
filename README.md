# LoRA + RAG: um LLM que estuda documentos e responde no meu estilo

Trabalho 13 da disciplina de IA (ADS, IFSP Capivari). Dois cadernos do Colab:

| Caderno | O que faz | Abrir |
|---|---|---|
| `notebooks/01_lora_estilo_felipe.ipynb` | Fine-tuning com LoRA (implementado à mão) do Qwen3.5-2B nos meus textos e export do `pesos.pt` | [Colab](https://colab.research.google.com/github/FelipP3reira/lora-rag-estilo/blob/main/notebooks/01_lora_estilo_felipe.ipynb) |
| `notebooks/02_rag_com_lora_estilo.ipynb` | Recria o modelo, carrega o `pesos.pt`, monta o RAG e compara base+RAG × LoRA+RAG × LoRA | [Colab](https://colab.research.google.com/github/FelipP3reira/lora-rag-estilo/blob/main/notebooks/02_rag_com_lora_estilo.ipynb) |

## Como rodar

1. Abra o Caderno 1 no Colab com GPU e execute tudo. No fim, ele copia o `pesos.pt` para o seu Google Drive.
2. Compartilhe o `pesos.pt` como "Qualquer pessoa com o link" e copie o ID do arquivo.
3. Abra o Caderno 2, cole o ID em `ID_PESOS_DRIVE` e execute tudo.

Nenhum arquivo é enviado manualmente para o Colab: o dataset vem deste repositório, o modelo vem do Hugging Face, as histórias vêm do repositório do professor e os artigos vêm da API da Wikipédia.

## Dados

`dados/estilo_felipe.jsonl`: 161 pares `instrução → resposta` escritos por mim:

- **21 posts do LinkedIn** (em português; compartilhamentos de terceiros ficaram de fora).
- **139 seções de README e descrições** dos meus repositórios no GitHub (`FelipP3reira` e `FelipePereiraEs`), sem código, tabelas, links nem linhas de configuração.
- **O README do meu teste de estágio**, o texto mais cru que eu tenho.

`dados/brutos/` guarda o texto extraído das duas fontes, e `scripts/build_dataset.py` gera o `.jsonl` a partir dele (`python scripts/build_dataset.py`).

Parte dos READMEs foi escrita com apoio de assistente de IA e revisada por mim. Por isso os posts do LinkedIn têm peso 3x no treino.

## Base de conhecimento do RAG

- As 6 histórias de [`caiohamamura/ia-transformers`](https://github.com/caiohamamura/ia-transformers).
- 15 artigos da Wikipédia em português (idempotência, cache, transações, ACID, teorema CAP, REST, JWT, injeção de SQL, XSS, funções hash, boleto bancário, PostgreSQL, deadlock, webhook e aprendizado de máquina), baixados pela API em tempo de execução. Conteúdo da Wikipédia sob CC BY-SA 4.0.
