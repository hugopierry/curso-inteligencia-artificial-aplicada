# ### 6. Correlação e distribuição

# - [ ] Análise de correlação.
# - [ ] Distribuição dos dados.


import pandas as pd
import matplotlib.pyplot as plt

caixas = pd.Series([1,2,3,4,5,5,6,10])

print(caixas.describe())

caixas.hist(bins=20)
# bins=20 = mostra 20 barras

# Correlação
df= pd.DataFrame({
    "caixas":[1,2,3,4,5,5,6,10],
    "horas_conferencia":[1,1,2,3,3,3,4,6],

})
print(df.corr())

plt.show()


#-------------------------------
# Correlação( vai de -1 a 1)

# -1 = andam em sentidos opostos
# 0 = sem relação
# 1 = andam juntas
#-------------------------------
# Resultado: caixas x horas_conferencia = 0.98 (andam quase juntas)
