import matplotlib.pyplot as plt

meses = ['jan', 'fev', 'mar', 'abr','maio', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']
vendas = [10, 35, 48, 17, 13, 96, 21, 63, 18, 54, 36, 23]
plt.figure()
plt.plot(meses, vendas)
plt.title('vendas de 2025')
plt.xlabel('meses')
plt.ylabel('vendas')

plt.savefig('grafico.png')
print('o gráfico foi salvo!') 