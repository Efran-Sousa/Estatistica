import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Carregando a base de dados
# Certifique-se de que o arquivo .csv e o seu script Python estão na mesma pasta
print("Carregando o arquivo... (isso pode levar alguns segundos)")
df = pd.read_csv('survey_results_public.csv')

# 2. Definindo a "População"
# Filtramos a coluna 'ConvertedCompYearly' removendo os valores vazios (NaN) com o dropna()
populacao = df['ConvertedCompYearly'].dropna()

# 3. Calculando os Parâmetros Populacionais
N = len(populacao)
media = populacao.mean()
mediana = populacao.median()
moda = populacao.mode()[0]  # O [0] garante que pegaremos apenas a primeira moda caso a base seja multimodal

# Atenção ao parâmetro ddof=0: Como estamos analisando a População inteira nesta etapa, 
# o divisor da fórmula deve ser N. Se não colocarmos ddof=0, o Pandas divide por N-1 (amostra).
variancia = populacao.var(ddof=0)
desvio_padrao = populacao.std(ddof=0)

print("\n--- 1. PARÂMETROS DA POPULAÇÃO ---")
print(f"Número de elementos (N): {N}")
print(f"Média Aritmética: $ {media:,.2f}")
print(f"Mediana: $ {mediana:,.2f}")
print(f"Moda: $ {moda:,.2f}")
print(f"Variância: {variancia:,.2f}")
print(f"Desvio Padrão: $ {desvio_padrao:,.2f}\n")

# Extra: Calculando o coeficiente de assimetria para o relatório
assimetria = populacao.skew()
print(f"Coeficiente de Assimetria (Skewness): {assimetria:.2f}")

# 4. Gerando o gráfico da distribuição de frequências
plt.figure(figsize=(10, 6))

# O histplot já cria o histograma. O parâmetro kde=True desenha a curva de densidade sobre as barras.
sns.histplot(populacao, bins=150, kde=True, color='steelblue')

plt.title('Distribuição de Frequências - Salário Anual dos Desenvolvedores (População)', fontsize=14)
plt.xlabel('Salário Anual em Dólares (USD)', fontsize=12)
plt.ylabel('Frequência Absoluta', fontsize=12)

# Ajuste do limite do eixo X
# A base de salários possui "outliers" milionários que esticam o gráfico até o infinito.
# Limitamos a visualização a salários de até $300.000 para enxergar melhor a "massa" de dados.
plt.xlim(0, 300000) 

plt.grid(axis='y', alpha=0.5)
plt.show()