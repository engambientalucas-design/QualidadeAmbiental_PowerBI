# Exports

Esta pasta armazena arquivos gerados automaticamente a partir das views oficiais do SQL Server.

## Arquivos Atuais

- `conformidade_resultados.csv`
- `resultados_fora_padrao.csv`
- `ranking_parametros_criticos.csv`
- `eficiencia_remocao_ete.csv`
- `manifest.json`

## Como Atualizar

Execute na raiz do projeto:

```powershell
C:\Users\lucas\AppData\Local\Python\pythoncore-3.14-64\python.exe .\scripts\exportar_views_powerbi.py --auth windows
```

## Papel no Projeto

Os CSVs sao uma camada local de consumo para o Power BI. Eles nao substituem o SQL Server como fonte oficial das regras e classificacoes ambientais.
