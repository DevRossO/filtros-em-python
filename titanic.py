import csv

# Lista de dicionarios com os dados dos passageiros do Titanic
titanic = []

# Abre o arquivo
with open('train.csv', mode='r') as arq:
    # lê os dados (a partir do pacote csv)
    dados_csv = csv.DictReader(arq)
    # acrescenta cada linha na lista de dicionarios titanic
    for linha in dados_csv:
        titanic.append(linha)

# Listagem dos passageiros selecionando a posição 0 e o nome
# print(titanic[0])
# print(titanic[0]['Name'])

def titulo (texto, simbolo='-'):
    print()
    print(texto.upper())
    print(simbolo*50)

# Dados do sexo feminino, quantidade que havia de mulheres, quantidade de sobreviventes e quantas morreram, e o mesmo para os homens
def dados_sexo():
    titulo("Dados por Sexo e Sobreviventes", "-")
    sexos = set(p['Sex'] for p in titanic)
    for sexo in sexos:
        passageiros_sexo = [p for p in titanic if p['Sex'] == sexo]
        total_passageiros = len(passageiros_sexo)
        sobreviventes = sum(1 for p in passageiros_sexo if p['Survived'] == '1')
        print(f"Sexo {sexo}: Total de passageiros: {total_passageiros}, Sobreviventes: {sobreviventes}")


# Média de idade dos passageiros e os 10 mais idosos
def dados_idade():
    titulo("Média das Idades e Top 10 mais idosos", "-")
    idades = [float(p['Age']) for p in titanic if p['Age']]
    media_idade = sum(idades) / len(idades)
    print(f"Média das idades: {media_idade:.2f}")
    print("Top 10 mais idosos:")
    for p in sorted(titanic, key=lambda x: float(x['Age']) if x['Age'] else 0, reverse=True)[:10]:
        print(f"{p['Name']} - {p['Age']} anos")


# Dados por classe, quantidade de passageiros e quantidade de sobreviventes
def dados_classe():
    titulo("Dados por Classe e Sobreviventes", "-")
    classes = set(p['Pclass'] for p in titanic)
    for classe in sorted(classes):
        passageiros_classe = [p for p in titanic if p['Pclass'] == classe]
        total_passageiros = len(passageiros_classe)
        sobreviventes = sum(1 for p in passageiros_classe if p['Survived'] == '1')
        print(f"Classe {classe}: Total de passageiros: {total_passageiros}, Sobreviventes: {sobreviventes}")

while True:
    titulo("Passageiros do Titanic", "-")
    print("1. Dados por Sexo e Sobreviventes")
    print("2. Média das Idades e Top 10 mais idosos")
    print("3. Dados por Classe e Sobreviventes")
    print("4. Finalizar")
    opcao = input("Escolha uma opção: ")
    if opcao == '1':
        dados_sexo()
    elif opcao == '2':
        dados_idade()
    elif opcao == '3':
        dados_classe()
    elif opcao == '4':
        print("Finalizando o programa...")
        break
    else:
        print("Opção inválida. Tente novamente.")