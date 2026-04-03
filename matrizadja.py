import matplotlib.pyplot as plt


estados = ["AC","AL","AP","AM","BA","CE","DF","ES","GO","MA","MT","MS","MG","PA","PB","PR","PE","PI","RJ","RN","RS","RO","RR","SC","SP","SE","TO"]

n = len(estados)

matriz = [[0 for _ in range(n)] for _ in range(n)]

def adicionarFronteira(estado1, estado2):
    i = estados.index(estado1)
    j = estados.index(estado2)
    matriz[i][j] = 1
    matriz[j][i] = 1

arestas = [
    ("AC", "RO"), ("AC", "AM"), ("AP", "PA"), ("AM", "RO"), ("AM", "RR"), ("AM", "MT"), ("AM", "PA"), ("RO", "MT"), ("RR", "PA"), ("PA", "MA"), ("PA", "TO"), ("PA", "MT"), ("AL", "BA"), ("AL", "PE"), ("AL", "SE"),
    ("BA", "SE"), ("BA", "PE"), ("BA", "PI"),("BA", "TO"), ("BA", "GO"), ("BA", "MG"), ("BA", "ES"), ("CE", "RN"), ("CE", "PB"), ("CE", "PE"), ("CE", "PI"), ("MA", "TO"), ("MA", "PI"), ("PB", "RN"), ("PB", "PE"),
    ("PE", "PI"), ("PI", "TO"), ("DF", "GO"), ("GO", "MT"), ("GO", "MS"), ("GO", "MG"), ("GO", "TO"), ("MT", "MS"), ("MT", "TO"), ("ES", "MG"), ("ES", "RJ"), ("MG", "RJ"), ("MG", "SP"), ("MG", "MS"), ("RJ", "SP"),
    ("PR", "SP"), ("PR", "MS"), ("PR", "SC"), ("SC", "RS"), ("SP", "MS")
]

for estado1, estado2 in arestas:
    adicionarFronteira(estado1, estado2)

graus = [sum(linha) for linha in matriz]

maior = max(graus)
menor = min(graus)

estado_maior = [estados[i] for i in range(n) if graus[i] == maior]
estado_menor = [estados[i] for i in range(n) if graus[i] == menor]

print("     ", end="")
for estado in estados:
    print(f"{estado:>3}", end=" ")
print()

for i in range(n):
    print(f"{estados[i]:>3} ", end=" ")
    for j in range(n):
        print(f"{matriz[i][j]:>3}", end=" ")
    print()




print()
print("o estado com maior número de vizinho é ", estado_maior)
print("ele tem", maior, "vizinhos" )


print()
print("o estado com menor número de vizinho é ", estado_menor)
print("ele tem", menor, "vizinhos" )




print()
print("vizinhos de", estado_maior, ":")
for estado in estado_maior:
    indice_maior = estados.index(estado)
    for j in range(n):
        if matriz[indice_maior][j] == 1:
            print(estados[j])

print()
print("vizinhos de", estado_menor, ":")

for estado in estado_menor:
    indice_menor = estados.index(estado)
    for j in range(n):
        if matriz[indice_menor][j] == 1:
            print(estados[j])


frequencia = {}

for grau in graus:
    if grau in frequencia:
        frequencia[grau] += 1
    else:
        frequencia[grau] = 1

plt.bar(frequencia.keys(), frequencia.values())
plt.xlabel("grau")
plt.ylabel("quantidade de Estados")
plt.title("histograma dos Graus dos Estados")
plt.show()