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
| Recorte | Rio de Janeiro, 2019–2023 (definido em `src/vestibular/config.py`) |

Significado das colunas: [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).

## Resultados

**1. Distúrbios vestibulares quase nunca chegam à internação como diagnóstico principal.**
Das 67.461 internações do SUS no Rio de Janeiro em janeiro de 2023, só 5 tinham diagnóstico
principal vestibular. Em 2019–2023 foram **44 internações de pessoas com 60 anos ou mais**,
num estado com mais de 16 milhões de habitantes: menos de uma por mês.

![Menos de 15 internações por ano no estado inteiro](reports/figures/admissions_per_year.png)

**2. Quando acontecem, o registro costuma trazer o sintoma, e não a causa.**
A tontura inespecífica (R42) responde por 52% das internações. A VPPB, o distúrbio vestibular
mais comum na clínica, por 18%.

![Metade é codificada como tontura inespecífica (R42)](reports/figures/admissions_by_diagnosis.png)

**3. Só o campo de diagnóstico principal é confiável.**
`DIAG_SECUN` tem o marcador `"0000"` em todas as linhas: *parece* 100% preenchida, mas não
contém informação. Os outros nove campos de diagnóstico secundário estão preenchidos em no
máximo 22% das internações. A tontura que acompanha outras internações, inclusive quedas,
fica invisível nestes dados.

![Só o diagnóstico principal é preenchido de forma confiável](reports/figures/diagnosis_fill_rates.png)

| Hipótese (escrita antes da análise) | Resultado |
| --- | --- |
| H1 Códigos inespecíficos dominam | ✅ Apoiada: R42 = 52% |
| H2 A taxa de internação sobe com a idade | ❔ Inconclusiva: só contagens, poucos casos |
| H3 Mais mulheres que homens | ❔ Inconclusiva: 20 mulheres vs 24 homens |
| H4 Queda em 2020–2021 (COVID-19) | ❔ Inconclusiva: 8 e 4 internações, depois 13 |
| H5 Internações curtas, mortalidade baixa | ✅ Em parte: 1 óbito em 5 anos |

**O que isso significa na prática:** os dados hospitalares não servem para planejar o cuidado
vestibular. A tontura em idosos é tratada, ou deixa de ser, na atenção primária e no
ambulatório, onde a reabilitação vestibular faz diferença. Uma codificação melhor (o
diagnóstico específico em vez do sintoma) e campos secundários preenchidos tornariam esses
pacientes visíveis.

Análise completa: [notebooks/03_analysis.ipynb](notebooks/03_analysis.ipynb).

## Limitações

- **Volume muito baixo.** 44 internações em 5 anos permitem só descrição: sem testes
  estatísticos, e diferenças de poucos casos não significam nada.
- **Só o diagnóstico principal.** Os campos de diagnóstico secundário estão quase vazios
  (ver resultado 3), então todos os números são um piso.
- **Só internações.** A maior parte da tontura é tratada no ambulatório ou no setor privado;
  aqui aparecem os casos mais graves, não a frequência da tontura na população.
- **Contagens, não taxas.** Comparar idade e sexo exigiria dados de população (IBGE).
- **Dado de faturamento.** O CID é preenchido para cobrança, e o mês de competência pode
  diferir do mês da internação (a sazonalidade usa a data da internação).
- **Um só estado.** A versão nacional (~1.600 arquivos mensais) fica como trabalho futuro.

## Próximos passos

- Rodar os 27 estados e calcular taxas por 100 mil idosos com a população do IBGE.
- Estudar **quedas** (CID-10 W00–W19), que aparecem nos dados hospitalares e têm relação
  direta com a disfunção vestibular em idosos.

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
