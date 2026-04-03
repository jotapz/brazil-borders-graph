estados = [
    "AC","AL","AP","AM","BA","CE","DF","ES","GO","MA","MT","MS",
    "MG","PA","PB","PR","PE","PI","RJ","RN","RS","RO","RR","SC","SP","SE","TO"
]

n = len(estados)

arestas = [
    ("AC","AM"), ("AC","RO"),
    ("AL","BA"), ("AL","PE"), ("AL","SE"),
    ("AP","PA"),
    ("AM","RR"), ("AM","PA"), ("AM","MT"), ("AM","RO"),
    ("BA","SE"), ("BA","PE"), ("BA","PI"), ("BA","TO"), ("BA","GO"), ("BA","MG"), ("BA","ES"),
    ("CE","RN"), ("CE","PB"), ("CE","PE"), ("CE","PI"),
    ("DF","GO"),
    ("ES","MG"), ("ES","RJ"),
    ("GO","TO"), ("GO","MT"), ("GO","MS"), ("GO","MG"),
    ("MA","PA"), ("MA","TO"), ("MA","PI"),
    ("MT","RO"), ("MT","PA"), ("MT","TO"), ("MT","MS"),
    ("MS","PR"), ("MS","SP"),
    ("MG","SP"), ("MG","RJ"),
    ("PA","RR"), ("PA","TO"),
    ("PB","RN"), ("PB","PE"),
    ("PI","TO"),
    ("PR","SC"), ("PR","SP"),
    ("RS","SC")
]

adj_temp = [[] for _ in range(n)]

for u, v in arestas:
    i = estados.index(u)
    j = estados.index(v)
    adj_temp[i].append(j)
    adj_temp[j].append(i)

beta = []
alpha = [0]

for i in range(n):
    beta.extend(adj_temp[i])
    alpha.append(len(beta))

def grau_lista_index(i):
    return alpha[i+1] - alpha[i]

def vizinhos_lista_index(i):
    return beta[alpha[i]:alpha[i+1]]

for i in range(n):
    print("Estado:", estados[i])
    print("Grau:", grau_lista_index(i))
    print("Vizinhos:")
    for viz in vizinhos_lista_index(i):
        print(estados[viz])
    print()