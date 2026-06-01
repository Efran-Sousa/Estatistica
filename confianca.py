import pandas as pd
import numpy as np
import scipy.stats as st

print("Carregando a base de dados...")
df = pd.read_csv('survey_results_public.csv')
populacao = df['ConvertedCompYearly'].dropna()

# 1. A Verdade Absoluta
media_pop = populacao.mean()
print(f"Média Populacional (A Verdade Absoluta): $ {media_pop:,.2f}\n")

nivel_confianca = 0.95
amostras_que_acertaram = 0
n_amostras = 100

print("Calculando o Intervalo de Confiança para 100 amostras...\n")
print("--- EXEMPLO DAS 5 PRIMEIRAS AMOSTRAS ---")

# 2. Extraindo as amostras e calculando os limites
for i in range(n_amostras):
    amostra = populacao.sample(frac=0.01) # Amostra de 1%
    n = len(amostra)
    media_amostral = amostra.mean()
    
    # O Erro Padrão é o desvio padrão da amostra dividido pela raiz quadrada de n
    erro_padrao = amostra.std(ddof=1) / np.sqrt(n)
    
    # Calculando os limites inferior e superior com 95% de confiança (Distribuição Normal - Z)
    limite_inf, limite_sup = st.norm.interval(nivel_confianca, loc=media_amostral, scale=erro_padrao)
    
    # 3. Verificando se a média real da população caiu DENTRO deste intervalo
    if limite_inf <= media_pop <= limite_sup:
        amostras_que_acertaram += 1
        status = "DENTRO"
    else:
        status = "FORA"
        
    # Imprimindo apenas as 5 primeiras para o relatório não ficar gigante
    if i < 5:
        print(f"Amostra {i+1}: Média = $ {media_amostral:,.2f}")
        print(f"         IC 95% = [$ {limite_inf:,.2f}  até  $ {limite_sup:,.2f}] -> {status}\n")

# 4. O Resultado Final para o Relatório
print("=====================================================")
print("--- RESULTADO FINAL DO TESTE DE CONFIANÇA ---")
print(f"Total de amostras extraídas: {n_amostras}")
print(f"Nível de Confiança Teórico Escolhido: {nivel_confianca * 100}%")
print(f"Amostras que contiveram a média populacional: {amostras_que_acertaram}")
print(f"Taxa de Acerto Prática: {amostras_que_acertaram / n_amostras * 100}%")
print("=====================================================")