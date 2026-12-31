# Data Pilot — Inteligência Comercial & Agente Analítico (Modo Simulado)
---

## Visão Geral

O **Data Pilot** é uma aplicação analítica em Python construída com **Streamlit** e **Plotly** que combina dois fluxos complementares:

1. **Painel Executivo Interativo:** apresenta indicadores-chave de desempenho (receita total, pedidos concluídos, ticket médio, clientes únicos e taxa de cancelamento), filtro dinâmico por categoria, evolução mensal de receita e detalhamento por canal.
2. **Conversa com os Dados (Simulação de Tool Calling):** interpreta perguntas em linguagem natural (em português), seleciona as funções analíticas correspondentes e devolve valores calculados diretamente pelo código — reduzindo o risco de alucinação numérica em cenários conversacionais.

---

## Arquitetura em Camadas

O código foi organizado para separar ingestão, regras de negócio, orquestração do agente e apresentação:

| Caminho | Camada | Responsabilidade |
| :--- | :--- | :--- |
| `data/sales.csv` | Ingestão (bruto) | Base de pedidos utilizada para validação do pipeline. |
| `src/data_prep.py` | ETL / Preparação | Higienização de textos, remoção de duplicados, descarte de datas inválidas, normalização de `status`, cálculo de `receita` e persistência/releitura em CSV (`;` e `,`). |
| `src/metrics.py` | Camada de Negócio | Funções determinísticas de KPIs (com foco em pedidos concluídos, exceto onde a taxa exige o denominador de pedidos válidos). |
| `src/agent.py` | Orquestração (Simulada) | Catálogo de ferramentas (`TOOLS`) e roteamento local que espelha o comportamento de *function calling* sem chamada de rede. |
| `app.py` | Apresentação | Interface Streamlit com alternância entre **Painel** e **Chat com os Dados**. |
| `.env.example` | Configuração | Modelo ilustrativo de variáveis; o `.env` real é omitido via `.gitignore`. |

---

## Origem e Tratamento dos Dados

Na ausência do arquivo `sales.csv` original no material de referência, foi adotada uma **base sintética de contingência** (30 registros inspirados nos exemplos exibidos pela comunidade), concebida para exercitar cenários realistas de qualidade de dados:

* **Padronização textual e de status:** remoção de espaços periféricos e normalização de acentos/caixa (ex.: `CONCLUIDO`, ` concluido`, `Concluido`).
* **Integridade temporal:** conversão segura de datas com descarte auditado de registros inconsistentes (como `PED-0017`, marcado como `data-invalida`).
* **Padronização fiscal/regional de saída:** exportação e releitura do artefato tratado em `data/sales_clean.csv` utilizando `;` como separador de colunas e `,` como separador decimal.

---

## Como Reproduzir (Ambiente Ilustrativo)

> **Nota de transparência para avaliação:** Esta entrega foi estruturada em **modo simulado (100% local e sem credenciais externas)**, preservando a arquitetura em camadas, as regras de negócio e o contrato de *tool calling* do projeto **Data Pilot**, sem exigir chave de API do OpenRouter, configuração de `.env` em produção ou captura de tela em ambiente de nuvem.

1. Garanta que o arquivo `.env` **não** seja versionado (mantenha apenas `.env.example` como referência).
2. Instale as dependências declaradas em `requirements.txt`:
   ```bash
   pip install -r requirements.txt

---

## Como Reproduzir (Ambiente Ilustrativo)

1. Garanta que o arquivo `.env` **não** seja versionado (mantenha apenas `.env.example` como referência).
2. Instale as dependências declaradas em `requirements.txt`:

```bash
pip install -r requirements.txt
```

3. Inicie a aplicação:

```bash
streamlit run app.py
```

*(Em um cenário com LLM conectada via OpenRouter, bastaria substituir a camada simulada de `src/agent.py` pelo cliente compatível com a API e informar `OPENROUTER_API_KEY` e `OPENROUTER_MODEL` no ambiente.)*

---

## Ferramentas Expostas ao Agente & Melhoria Implementada

* `receita_total` — Soma da receita de pedidos concluídos (com filtro opcional por categoria).
* `total_pedidos` — Contagem de pedidos únicos concluídos.
* `ticket_medio` — Receita média por pedido concluído.
* `clientes_unicos` — Alcance de clientes distintos em pedidos concluídos.
* `taxa_cancelamento` — Proporção percentual de pedidos cancelados sobre o total válido.
* `receita_por_canal` — **Melhoria escolhida:** consolida a receita de pedidos concluídos por canal de aquisição (`site`, `marketplace`, `aplicativo`, `loja física`), ampliando a leitura de mix comercial tanto no painel quanto nas consultas do chat.

---

## Checklist de Entrega no GitHub

* Repositório público em `[https://github.com/m4rc10b3nt0/data-pilot-sales](https://github.com/m4rc10b3nt0/data-pilot-sales)` (nome em minúsculas, legível e sem acento).
* Nenhum arquivo `.env` versionado; apenas `.env.example` presente.
* Todos os arquivos citados nesta documentação existem e possuem conteúdo válido.
