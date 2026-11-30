# Tontura e distúrbios vestibulares em idosos — internações no SUS

Com que frequência idosos são internados no SUS por tontura e distúrbios vestibulares,
por quais diagnósticos, a que custo, e quem é mais afetado?

O projeto responde essas perguntas com microdados públicos do SUS, usando Python e pandas.
Foi feito por um fisioterapeuta vestibular, então o contexto clínico orienta as escolhas da análise.

> 🇺🇸 [Read in English](README.md)

## Como ler este projeto

Os notebooks contam a história em ordem; o código em `src/vestibular/` faz o trabalho.

| Etapa | Notebook | O que responde |
| --- | --- | --- |
| 0 | [Pergunta e hipóteses](notebooks/00_question_and_hypotheses.ipynb) | Por que o projeto existe, o que esperamos encontrar, recorte, ética |
| 1 | [Fonte dos dados](notebooks/01_data_source.ipynb) | O que é o SIH/SUS, como obter, que tipo de dado é |
| 2 | [ETL](notebooks/02_etl.ipynb) | Extrair → transformar → carregar, funil de filtros, qualidade |
| 3 | [Análise](notebooks/03_analysis.ipynb) | Cada hipótese testada, uma seção para cada |
| 4 | [Resultados e dataviz](notebooks/04_findings_dataviz.ipynb) | Gráficos finais em linguagem simples |

## Perguntas

1. Como as internações mudaram ao longo dos anos?
2. Quais diagnósticos levam a mais internações (VPPB, Ménière, neurite vestibular, tontura inespecífica)?
3. Como faixa etária e sexo se relacionam com as internações?
4. Qual o tempo de permanência, o custo para o SUS e a mortalidade hospitalar?

## Dados

| | |
| --- | --- |
| Fonte | SIH/SUS — Sistema de Informações Hospitalares, DATASUS (arquivo RD) |
| Acesso | [PySUS](https://github.com/AlertaDengue/PySUS) |
| População | 60 anos ou mais (Estatuto da Pessoa Idosa) |
| Diagnósticos | CID-10 principal: R42, H81 (H81.0 Ménière, H81.1 VPPB, H81.2 neuronite), H82 |
| Recorte | Definido em `src/vestibular/config.py` (padrão: Rio de Janeiro, 2019–2023) |

Significado das colunas: [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).

## Resultados

_Em breve — resultados e gráficos entram após a primeira execução completa._

## Limitações

- **Só internações.** A maior parte da tontura é tratada no ambulatório ou no setor privado;
  aqui aparecem os casos mais graves, não a frequência da tontura na população.
- **Só o diagnóstico principal.** Tontura registrada como diagnóstico secundário não entra,
  então os números são um piso.
- **Qualidade da codificação.** O CID é preenchido para faturamento e pode ser inespecífico (R42 em vez de um H81 preciso).

## Como rodar

Precisa de Python 3.11 ou mais novo.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

python scripts/run_pipeline.py     # baixar → limpar → analisar → gráficos
pytest                             # testes
```

Os gráficos ficam em `reports/figures/`. Arquivos já baixados são pulados,
então dá para parar e continuar depois.
