import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Carregando a base de dados...")
df = pd.read_csv('survey_results_public.csv')
populacao = df['ConvertedCompYearly'].dropna()

# Parâmetros da População (para comparação)
media_pop = populacao.mean()
var_pop = populacao.var(ddof=0)

# Listas para guardar os resultados de cada uma das 100 amostras
medias_amostrais = []
variancias_amostrais = []
somas_amostrais = []

print("Extraindo 100 amostras e processando os cálculos...")

# Retirando 100 amostras de 1% da população
for i in range(100):
    # frac=0.01 retira 1%. Sem o random_state para que cada amostra seja única e aleatória
    amostra = populacao.sample(frac=0.01) 
    
    # Guardando a média, variância (ddof=1 para amostra) e a soma de cada amostra [cite: 25, 31]
    medias_amostrais.append(amostra.mean())
    variancias_amostrais.append(amostra.var(ddof=1))
    somas_amostrais.append(amostra.sum())

# Calculando a Esperança Matemática (a média dos 100 resultados) [cite: 26, 29]
esperanca_media = np.mean(medias_amostrais)
esperanca_variancia = np.mean(variancias_amostrais)

# Calculando parâmetros da SOMA das amostras [cite: 31]
media_da_soma = np.mean(somas_amostrais)
var_da_soma = np.var(somas_amostrais, ddof=1)
std_da_soma = np.std(somas_amostrais, ddof=1)

# Imprimindo a comparação teórica
print("\n--- ESPERANÇA MATEMÁTICA vs POPULAÇÃO ---")
print(f"Média da População:        $ {media_pop:,.2f}")
print(f"Esperança das Médias:      $ {esperanca_media:,.2f} ")
print(f"-> Diferença: {((esperanca_media - media_pop)/media_pop)*100:.3f}%")

print(f"\nVariância da População:    {var_pop:,.2f}")
print(f"Esperança das Variâncias:  {esperanca_variancia:,.2f} ")
print(f"-> Diferença: {((esperanca_variancia - var_pop)/var_pop)*100:.3f}%")

print("\n--- PARÂMETROS DA SOMA DAS AMOSTRAS --- [cite: 31]")
print(f"Média das Somas:           $ {media_da_soma:,.2f}")
print(f"Variância das Somas:       {var_da_soma:,.2f}")
print(f"Desvio Padrão das Somas:   $ {std_da_soma:,.2f}")

# Gerando o gráfico da SOMA das amostras 
plt.figure(figsize=(10, 6))
sns.histplot(somas_amostrais, bins=15, kde=True, color='mediumseagreen')

plt.title('Distribuição da Soma de 100 Amostras (Teorema Central do Limite)', fontsize=14)
plt.xlabel('Valor da Soma dos Salários na Amostra (USD)', fontsize=12)
plt.ylabel('Frequência (Quantidade de Amostras)', fontsize=12)
plt.grid(axis='y', alpha=0.5)

plt.tight_layout()
plt.show()