from matplotlib import pyplot as plt

estados = ["AC","AL","AP","AM","BA","CE","DF","ES","GO","MA","MT","MS",
           "MG","PA","PB","PR","PE","PI","RJ","RN","RS","RO","RR","SC","SP","SE","TO"]

arestas = [
    ("AC", "RO"), ("AC", "AM"),
    ("AP", "PA"),
    ("AM", "RO"), ("AM", "RR"), ("AM", "MT"), ("AM", "PA"),
    ("RO", "MT"),
    ("RR", "PA"),
    ("PA", "MA"), ("PA", "TO"), ("PA", "MT"),
    ("AL", "BA"), ("AL", "PE"), ("AL", "SE"),
    ("BA", "SE"), ("BA", "PE"), ("BA", "PI"), ("BA", "TO"), ("BA", "GO"), ("BA", "MG"), ("BA", "ES"),
    ("CE", "RN"), ("CE", "PB"), ("CE", "PE"), ("CE", "PI"),
    ("MA", "TO"), ("MA", "PI"),
    ("PB", "RN"), ("PB", "PE"),
    ("PE", "PI"),
    ("PI", "TO"),
    ("DF", "GO"),
    ("GO", "MT"), ("GO", "MS"), ("GO", "MG"), ("GO", "TO"),
    ("MT", "MS"), ("MT", "TO"),
    ("ES", "MG"), ("ES", "RJ"),
    ("MG", "RJ"), ("MG", "SP"), ("MG", "MS"),
    ("RJ", "SP"),
    ("PR", "SP"), ("PR", "MS"), ("PR", "SC"),
    ("SC", "RS"),
    ("SP", "MS")
]

n_vertices = len(estados)
n_arestas = len(arestas)

edges = [f"e{i+1}" for i in range(n_arestas)]

matriz_incidencia = [[0 for _ in range(n_arestas)] for _ in range(n_vertices)]


for j in range(n_arestas):
    v1, v2 = arestas[j]

    i1 = estados.index(v1)
    i2 = estados.index(v2)

    matriz_incidencia[i1][j] = 1
    matriz_incidencia[i2][j] = 1




print("\nMATRIZ DE INCIDÊNCIA:\n")

print("      ", end="")
for nome in edges:
    print(f"{nome:>4}", end=" ")
print()

for i in range(n_vertices):
    print(f"{estados[i]:>3}   ", end="")
    for j in range(n_arestas):
        print(f"{matriz_incidencia[i][j]:>4}", end=" ")
    print()



print("\nLegenda das Arestas:")
for i in range(n_arestas):
    print(f"{edges[i]} = {arestas[i][0]} - {arestas[i][1]}")



graus = [sum(linha) for linha in matriz_incidencia]

maior = max(graus)
menor = min(graus)

estado_maior = [estados[i] for i in range(n_vertices) if graus[i] == maior]
estado_menor = [estados[i] for i in range(n_vertices) if graus[i] == menor]

print()
print("o estado com maior número de vizinho é ", estado_maior)
print("ele tem", maior, "vizinhos" )


print()
print("o estado com menor número de vizinho é ", estado_menor)
print("ele tem", menor, "vizinhos" )

print()


print("vizinhos de", estado_maior, ":")
for estado in estado_maior:
    indice = estados.index(estado)
    for j in range(n_arestas):
        if matriz_incidencia[indice][j] == 1:
            v1, v2 = arestas[j]
            if v1 == estado:
                print(v2)
            else:
                print(v1)

print("vizinhos de", estado_menor, ":")
for estado in estado_menor:
    indice = estados.index(estado)
    for j in range(n_arestas):
        if matriz_incidencia[indice][j] == 1:
            v1, v2 = arestas[j]
            if v1 == estado:
                print(v2)
            else:
                print(v1)

frequencia = {}

for grau in graus:
    if grau in frequencia:
        frequencia[grau] += 1
    else:
        frequencia[grau] = 1


plt.bar(sorted(frequencia.keys()),
        [frequencia[k] for k in sorted(frequencia.keys())])

plt.xlabel("grau")
plt.ylabel("quantidade de Estados")
plt.title("histograma dos graus")
plt.show()
