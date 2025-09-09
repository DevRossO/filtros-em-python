clientes = [
    {"nome": "Ana Santos", "idade": 28,},
    {"nome": "Bruno Pereira", "idade": 35,},
    {"nome": "Carla Costa", "idade": 22,},
    {"nome": "Daniel Silva", "idade": 30,},
    {"nome": "Eva Ferreira", "idade": 27,},
]

print(clientes[0])
print(clientes[0]['nome'])


# Operações de inserção e remoção
clientes.append({"nome": "Fabio Lima", "idade": 40,})
clientes.pop(0)

# Listagem dps dados de lista de dicionarios
for num, cliente in enumerate(clientes, start=1):
    print(f"{num} - {cliente['nome']} - {cliente['idade']} anos")

# Ordenar/classificar a lista de dicionários
# lambda palavra reservada do python para criar funções anônimas
# semelhante a arrow function do JS
clientes2 = sorted(clientes, key=lambda cliente: cliente['nome'])

print("-"*50)

# Ordenar em ordem descrescente de idade
clientes3 = sorted(clientes, key=lambda cliente: cliente['idade'], reverse=True)
print(clientes3)