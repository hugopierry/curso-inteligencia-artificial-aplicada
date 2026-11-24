
### 5. Estatística

# - [ ] Média.
# - [ ] Mediana.
# - [ ] Desvio padrão.
import pandas as pd


print("Relaçao de funcionários e salários R$: ")

df = pd.read_excel("salarios_outlier.ods",engine="odf" )
print(df)

# cria uma nova coluna formatada
df["Salário formatados (R$)"] = df["Salário (R$)"].apply(
    lambda x:f"R$ {x:,.2f}".replace(",","X").replace(".",",").replace("X",".")
)

print(df)

# calcula as estástisticas
media = df["Salário (R$)"].mean()
mediana = df["Salário (R$)"].median()
desvio = df["Salário (R$)"].std()

print("\nEstatísticas de salários R$: ")
# formata cada saída para padrão de moeda brasileira
print(f"\nMédia: R$ {media:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
print(f"Mediana: R$ {mediana:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
print(f"Desvio padrão: R$ {desvio:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

