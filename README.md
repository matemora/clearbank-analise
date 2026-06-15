# 🏦 Análise Financeira ClearBank

Este projeto foi desenvolvido como o desafio final do módulo de Python da Rocketseat. Ele consiste em uma ferramenta de processamento e análise de dados financeiros para a fintech fictícia **ClearBank**.

## 📋 Sobre o Desafio
O objetivo principal é transformar um arquivo de transações bruto (`.csv`), muitas vezes contendo erros de preenchimento e dados inconsistentes, em um relatório estruturado e informativo (`.json` e relatório em terminal).

### Principais Objetivos:
- Validar e limpar registros financeiros.
- Calcular métricas mensais (Saldo, Média, Máximo, Mínimo).
- Identificar transações suspeitas (acima de R$ 10.000,00).
- Gerar visualizações de dados para auxílio na tomada de decisão.

## 🛠️ Tecnologias e Bibliotecas
- **Linguagem:** Python 3.12+
- **Processamento Nativo:** `csv`, `json`, `datetime` (Requisitos Obrigatórios).
- **Análise de Dados:** `pandas` (Requisito Opcional).
- **Visualização:** `matplotlib` (Requisito Opcional).

## 🚀 Como Executar a Solução

1. **Ambiente:** O projeto foi desenvolvido em um Jupyter Notebook (`.ipynb`), podendo ser executado no VS Code, Jupyter Lab ou Google Colab.
2. **Dependências:** Caso queira executar a parte opcional de análise e gráficos, instale as bibliotecas necessárias:
   ```bash
   pip install pandas matplotlib
   ```
3. **Execução:**
   - Abra o arquivo `desafio-final.ipynb`.
   - Execute a célula de **Preparação dos Dados** para gerar o arquivo `transacoes.csv` de teste.
   - Execute as demais células em sequência para processar os dados e gerar os relatórios.

## 📊 Estrutura da Solução

O código foi organizado seguindo princípios de modularidade:
- `validar_transacao()`: Garante que apenas dados íntegros entrem na análise.
- `ler_transacoes()`: Lê o arquivo de transações com tratamento de erro.
- `gerar_relatorio()`: Consolida a inteligência de negócio e cálculos matemáticos.
- `salvar_json()`: Exporta os resultados seguindo o esquema solicitado.
- `exibir_relatorio()`: Formatação amigável para o usuário no terminal.

## 📁 Arquivos Gerados
- `transacoes.csv`: Banco de dados bruto para processamento.
- `analise_pandas.py`: Script alternativo utilizando a biblioteca Pandas.
- `relatorio.json`: Resumo executivo em formato JSON contendo o resumo mensal e a lista de suspeitas.
- `grafico.png`: Gráfico de barras mostrando o saldo (Crédito - Débito) de cada mês.

## 📝 Exemplo de Saída (JSON)
```json
{
  "gerado_em": "2026-06-14",
  "total_transacoes_validas": 15,
  "resumo_mensal": {
    "2026-01": {
      "quantidade": 4,
      "total_credito": 15500.0,
      "saldo": 13350.0
    }
  },
  "transacoes_suspeitas": [...]
}
```

---
**Desenvolvido por Mateus Batista** durante o Assessment da Rocketseat.