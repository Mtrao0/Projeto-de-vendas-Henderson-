matriz = [
    [1,2,3],
    [3,2,1],
    [10,11,12]

]

print('matriz: ')
for linha in matriz:
    print('matriz')

soma = []
for i in range (3):
    soma = sum(matriz[i])
    soma.append(soma)
    print(f" soma da linha{i+1}:{soma}")

maior_soma=max(soma)
linha_maior=soma.index (maior_soma)+1
print(f'a linha {linha_maior} teve a maior soma: {maior_soma}')