
# Introdução

# O Matplotlib é uma das bibliotecas mais poderosas para criação de gráficos em Python.

# Com ele, é possível criar desde gráficos simples até visualizações avançadas
# e interativas.

# Existem várias formas de utilizar o Matplotlib, mas vamos começar pelo básico.

#======================================================================================
# Gráficos de Linha

import matplotlib.pyplot as plt

x = [1,2,3,4,5] # horizontal
y = [1,4,9,16,25] # vertical 

plt.plot(x, y)
plt.show()

#======================================================================================
# Personalizando gráficos

x = [1,2,3,4,5] # horizontal
y = [1,4,9,16,25] # vertical 

plt.plot(x, y, marker='o', linestyle ='-', color='g')
plt.xlabel('Valores de X')
plt.ylabel("Valores de Y")
plt.title("Gráfico de linha")
plt.grid(True)
plt.show()

# marker='o': marca cada ponto de dado com uma bolinha.
# linestyle='-': liga os pontos com uma linha contínua.
# color='r': cor vermelha (red).

#======================================================================================
# Gráficos de Barra

# Para criar um gráfico de barras, podemos utilizar a função bar do Matplotlib.

categoria = ['A', 'B', 'C', 'D', 'E']
valores = [10,23,17,12,15]

plt.bar(categoria, valores)
plt.xlabel('Categoria')
plt.ylabel('Valores')
plt.title('Gráfico de Barras')
plt.show()

# #======================================================================================
# # Gráficos de Dispersão

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.scatter(x, y)

plt.scatter(x, y)
plt.xlabel('Valores de X')
plt.ylabel('Valores de Y')
plt.title('Gráfico de Dispersão')
plt.show()

#======================================================================================
# Gráfico em 3D

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = [1,2,3,4] # posição da barra em x
y = [1,1,2,2] # posição da barra em y
z = [0,0,0,0] # base das barras (começa em 0)

dx = 0.5       # largura em x
dy = 0.5       # largura em y
dz = [5,3,8,1] # altura (o valor de verdade)

ax.bar3d(x,y,z,dx,dy,dz, color='r')

ax.set_xlabel('X')
ax.set_ylabel("Y")
ax.set_zlabel("Altura")
plt.show()


# 111 é um atalho de três números juntos: linhas, colunas, posição.

# 1º dígito: quantas linhas de gráficos a figura tem
# 2º dígito: quantas colunas
# 3º dígito: qual posição você está usando

# Então 111 = 1 linha, 1 coluna, gráfico na posição 1. Ou seja,
# um único gráfico ocupando a figura toda.

# Equivale a escrever fig.add_subplot(1, 1, 1).

#======================================================================================
# Gráfico de Pizza
categoria = ['Medicamentos', 'Perfumaria', 'Correlatos', 'Alimentos e conveniência']
valores = [40,30,20,10]

plt.pie(
    valores,
    labels=categoria,
    autopct='%1.1f%%',
    startangle =90
)
plt.title("Distribuição de recebimento")
plt.show()

# Elemento	Significado
# autopct	Define a formatação dos percentuais exibidos
# %1.1f	Exibe um número decimal com uma casa após a vírgula
# %%	Exibe o símbolo de porcentagem (%)