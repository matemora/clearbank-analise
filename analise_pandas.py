import pandas as pd
import json
import os
from datetime import datetime

# Configurações Globais (Idênticas ao Notebook)
ARQUIVO_ENTRADA = 'transacoes.csv'
ARQUIVO_SAIDA = 'relatorio_pandas.json'
LIMITE_SUSPEITO = 10000.00

def formatar_moeda(valor):
    """Formata valores para o padrão R$ 1.234,56"""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def ler_e_validar_pandas(caminho):
    """Lê o CSV e separa válidos de inválidos usando Pandas."""
    if not os.path.exists(caminho):
        print(f"Erro: O arquivo {caminho} não foi encontrado.")
        return None, 0, 0

    # Lê todas as linhas para contar o total
    df_raw = pd.read_csv(caminho)
    total_lidas = len(df_raw)

    # Cópia para processamento
    df = df_raw.copy()

    # Conversão e Validação (R2, R4, R8)
    df['id'] = pd.to_numeric(df['id'], errors='coerce')
    df['valor'] = pd.to_numeric(df['valor'], errors='coerce')
    df['data'] = pd.to_datetime(df['data'], errors='coerce', format='%Y-%m-%d')
    df['tipo'] = df['tipo'].astype(str).str.lower()

    # Filtros de limpeza
    mask_valid = (
        df['id'].notnull() &
        df['cliente_id'].notnull() & (df['cliente_id'].astype(str).str.strip() != "") &
        df['data'].notnull() &
        df['valor'].notnull() & (df['valor'] > 0) &
        df['tipo'].isin(['credito', 'debito'])
    )

    df_validas = df[mask_valid].copy()
    invalidas_count = total_lidas - len(df_validas)
    
    return df_validas, total_lidas, invalidas_count

def gerar_metricas_pandas(df):
    """Calcula métricas mensais e identifica suspeitas."""
    df['mes'] = df['data'].dt.strftime('%Y-%m')

    # 1. Identificar Suspeitas
    df_suspeitas = df[df['valor'] > LIMITE_SUSPEITO].copy()
    suspeitas_list = df_suspeitas.to_dict('records')

    # 2. Agrupamento Mensal
    # Estatísticas básicas
    resumo_base = df.groupby('mes')['valor'].agg(
        quantidade='count',
        maior_valor='max',
        menor_valor='min',
        media='mean'
    ).reset_index()

    # Totais por tipo (credito/debito)
    totais_tipo = df.pivot_table(index='mes', columns='tipo', values='valor', aggfunc='sum', fill_value=0)
    totais_tipo = totais_tipo.rename(columns={'credito': 'total_credito', 'debito': 'total_debito'}).reset_index()

    # Merge e cálculos finais
    resumo = pd.merge(resumo_base, totais_tipo, on='mes')
    resumo['saldo'] = resumo['total_credito'] - resumo['total_debito']
    
    # Converte o DataFrame de resumo em um dicionário no formato do JSON esperado
    resumo_dict = resumo.set_index('mes').to_dict('index')
    
    return resumo_dict, suspeitas_list

def salvar_json(resumo, suspeitas, validas, invalidas, caminho):
    """Exporta para JSON seguindo exatamente o formato do notebook."""
    # Formatação de datas das suspeitas
    suspeitas_formatadas = [
        {
            "id": int(s['id']),
            "cliente_id": str(s['cliente_id']),
            "data": s['data'].strftime('%Y-%m-%d'),
            "valor": float(s['valor'])
        } for s in suspeitas
    ]

    data_json = {
        "gerado_em": datetime.now().strftime("%Y-%m-%d"),
        "total_transacoes_validas": int(validas),
        "total_transacoes_invalidas": int(invalidas),
        "resumo_mensal": resumo,
        "transacoes_suspeitas": suspeitas_formatadas
    }
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(data_json, f, indent=2, ensure_ascii=False)

def exibir_relatorio_pandas(resumo, suspeitas, lidas, validas, invalidas, df):
    """Imprime o relatório no terminal seguindo o padrão ClearBank."""
    print("\n" + "="*40)
    print("   RELATÓRIO CLEARBANK - PANDAS OPS")
    print("="*40)
    print(f"Total de linhas lidas: {lidas}")
    print(f"Linhas válidas: {validas}")
    print(f"Linhas inválidas: {invalidas}")
    
    if not df.empty:
        data_min = df['data'].min()
        data_max = df['data'].max()
        dias_diff = (data_max - data_min).days
        print(f"Período: {data_min.date()} -> {data_max.date()} ({dias_diff} dias)")

    print("\n===== RELATÓRIO MENSAL =====")
    for mes in sorted(resumo.keys()):
        m = resumo[mes]
        print(f"\nMês: {mes}")
        print(f"  Transações:   {int(m['quantidade'])}")
        print(f"  Total crédito: {formatar_moeda(m['total_credito'])}")
        print(f"  Total débito:  {formatar_moeda(m['total_debito'])}")
        print(f"  Saldo:         {formatar_moeda(m['saldo'])}")
        print(f"  Média:         {formatar_moeda(m['media'])}")
        print(f"  Maior valor:   {formatar_moeda(m['maior_valor'])}")
        print(f"  Menor valor:   {formatar_moeda(m['menor_valor'])}")

    print("\n===== TRANSAÇÕES SUSPEITAS =====")
    if not suspeitas:
        print("Nenhuma transação suspeita encontrada.")
    else:
        for s in suspeitas:
            print(f"ID: {int(s['id'])} | Cliente: {s['cliente_id']} | "
                  f"Data: {s['data'].date()} | Valor: {formatar_moeda(s['valor'])}")

def main():
    df_validas, total, invalidas = ler_e_validar_pandas(ARQUIVO_ENTRADA)
    
    if df_validas is not None:
        resumo, suspeitas = gerar_metricas_pandas(df_validas)
        
        # Exportação
        salvar_json(resumo, suspeitas, len(df_validas), invalidas, ARQUIVO_SAIDA)
        
        # Exibição
        exibir_relatorio_pandas(resumo, suspeitas, total, len(df_validas), invalidas, df_validas)

if __name__ == "__main__":
    main()