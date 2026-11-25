import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_excel(r"C:\Users\hugop\OneDrive\Desktop\Curso Inteligência Artificial aplicada\planilha_matplotlib.xlsx")
print(df)

fig, ax = plt.subplots(figsize=(10, 6))
# 10: largura do gráfico.
# 6: altura do gráfico.

barras1 = ax.bar(df["Mês"], df['Entradas'], label="Entradas")
barras2 = ax.bar(df["Mês"], df["Saídas"], label="Saídas")
barras3 = ax.bar(df["Mês"], df["Saldo"], label="Saldo")

# Adicionando valores nas colunas
ax.bar_label(barras1, padding=3)
ax.bar_label(barras2, padding=3)
ax.bar_label(barras3, padding=3)

ax.set_title("Movimentação mensal de estoque")
ax.set_xlabel("Mês")
ax.set_ylabel("Quatidade")

ax.legend()
plt.tight_layout()
plt.show()


