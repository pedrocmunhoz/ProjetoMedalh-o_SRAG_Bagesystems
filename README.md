# Arquitetura Medalhão para SRAG no Brasil

Este projeto organiza as notificações de síndrome respiratória aguda grave do SIVEP-Gripe nos estágios Bronze, Silver e Ouro. A base usa os oito arquivos oficiais de 2019 a 2026 do lote de 23/03/2026. O painel permite acompanhar notificações, hospitalizações, internações em UTI e óbitos por SRAG.

## Painel e dados do Ouro

Baixe o repositório, extraia os arquivos e abra `painel_srag.html` no navegador. O painel funciona offline. Os filtros usam ano de notificação, UF de residência e classificação final. O botão **Baixar CSV do filtro** exporta a tabela do recorte.

O arquivo `data/ouro/srag_mensal_uf_classificacao.csv` é a tabela agregada. Use ponto e vírgula como delimitador e a localidade Português (Brasil) para importá-lo no Excel ou Power BI.

## Reprodução no VS Code

Abra a pasta do projeto no VS Code e selecione o mesmo kernel Python para os três notebooks. Instale as dependências com `python -m pip install -r requirements.txt` ou rode `%pip install -r requirements.txt` em uma célula Jupyter.

| Camada | Notebook | Resultado |
| --- | --- | --- |
| Bronze | `01_bronze_srag.ipynb` | CSVs de 2019 a 2026 e manifesto em `data/bronze/` |
| Silver | `02_silver_srag.ipynb` | Parquets anuais e manifesto em `data/silver/` |
| Ouro | `03_ouro_srag.ipynb` | CSV agregado em `data/ouro/` e atualização do `painel_srag.html` |

Execute na ordem da tabela. Se já tiver os CSVs `srag_2019.csv` a `srag_2026.csv`, coloque-os em `data/bronze/` para o Bronze reaproveitá-los. Os oito arquivos oficiais somam aproximadamente 4,8 GB. As pastas Bronze e Silver são geradas localmente pelo fluxo e estão registradas no `.gitignore`.

## Conferência dos resultados

O lote tem **4.481.997 notificações**. A Silver preservou esse total e a soma da coluna `notificacoes` no Ouro conferiu com a Silver em **11.943 grupos**. O maior volume mensal foi de **301.692 notificações em março de 2021**. Os dados de 2026 são parciais. Três notificações datadas de 2018 integram o total do lote de arquivos de 2019 a 2026.

## Material para entrega

- [Apresentação em PowerPoint](docs/apresentacao_srag.pptx)
- [Trabalho escrito no modelo da SBC](docs/projeto_srag_sbc.pdf)
- [Como editar o trabalho](docs/artigo_sbc/COMO-EDITAR.md)
- [Roteiro de apresentação](docs/roteiro-apresentacao.md)
- [Como publicar o repositório no GitHub](docs/GITHUB.md)

Os dados vêm do SIVEP-Gripe, do Ministério da Saúde. [Arquivo oficial de 2019 no lote](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SRAG/2019/INFLUD19-23-03-2026.csv)
