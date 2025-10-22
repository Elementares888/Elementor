# Estruturas de Controle

# // Controle "if" e "else"
nota = 7

if nota >= 5:
    print("Aprovado!")
else:
    print("Reprovado.")

    print("Fim da avaliação.")

nota = 6

if nota >= 7:
    print("Aprovado!")
elif nota >=5:
    print("Recuperação!")
else:
    print("Reprovado!")


# Função "for"
for i in range(5):
    print(i)

alunos = ["Ana", "Bruno", "Carla", "Daniel"]
for nome in alunos:
    print(nome)

# Função "while"
contador = 0

while contador <5:
    print(f"Contando: {contador}")

    contador += 1
    
print("Loop encerrado!")