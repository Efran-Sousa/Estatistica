import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Carregando a base de dados...")
df = pd.read_csv('survey_results_public.csv')
populacao = df['ConvertedCompYearly'].dropna()

# Guardando os parâmetros populacionais para comparação
N_pop = len(populacao)
media_pop = populacao.mean()
var_pop = populacao.var(ddof=0)
std_pop = populacao.std(ddof=0)

# Definindo as proporções pedidas no trabalho
proporcoes = [0.01, 0.05, 0.10]
nomes_proporcoes = ['1%', '5%', '10%']

# Preparando a figura para os 3 gráficos
fig, eixos = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Distribuição de Frequências - Variação do Tamanho da Amostra', fontsize=16)

for i, prop in enumerate(proporcoes):
    # 1. Retirando a amostra aleatória (random_state garante que sortearemos sempre os mesmos números para o teste)
    amostra = populacao.sample(frac=prop, random_state=42)
    n_amostra = len(amostra)
    
    # 2. Calculando os estimadores da AMOSTRA
    # ATENÇÃO: Agora usamos ddof=1 pois é uma amostra (fórmula divide por n-1)
    media_amostra = amostra.mean()
    mediana_amostra = amostra.median()
    moda_amostra = amostra.mode()[0]
    var_amostra = amostra.var(ddof=1) 
    std_amostra = amostra.std(ddof=1)
    
    # 3. Calculando o erro percentual em relação à População
    erro_media = ((media_amostra - media_pop) / media_pop) * 100
    erro_var = ((var_amostra - var_pop) / var_pop) * 100
    erro_std = ((std_amostra - std_pop) / std_pop) * 100
    
    # Imprimindo os resultados no terminal
    print(f"\n--- RESULTADOS PARA A AMOSTRA DE {nomes_proporcoes[i]} ---")
    print(f"Tamanho da Amostra (n): {n_amostra}")
    print(f"Média: $ {media_amostra:,.2f} (Diferença: {erro_media:+.2f}%)")
    print(f"Mediana: $ {mediana_amostra:,.2f}")
    print(f"Moda: $ {moda_amostra:,.2f}")
    print(f"Variância: {var_amostra:,.2f} (Diferença: {erro_var:+.2f}%)")
    print(f"Desvio Padrão: $ {std_amostra:,.2f} (Diferença: {erro_std:+.2f}%)")
    
    # 4. Gerando os gráficos individuais
    sns.histplot(amostra, bins=50, kde=True, ax=eixos[i], color='coral')
    eixos[i].set_title(f'Amostra de {nomes_proporcoes[i]} (n={n_amostra})')
    eixos[i].set_xlabel('Salário Anual (USD)')
    eixos[i].set_ylabel('Frequência')
    eixos[i].set_xlim(0, 300000)

plt.tight_layout()
plt.show()