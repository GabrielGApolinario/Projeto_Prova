# desafio_01_SistemadeVotacao.py

votos = []

while True:
    voto = input("Digite o candidato (Ana, Bruno, Carlos) ou 'fim' para encerrar: ").strip().capitalize()
    
    if voto == "Fim":
        break
    
    if voto in ["Ana", "Bruno", "Carlos"]:
        votos.append(voto)
    else:
        print("Candidato inválido! Tente novamente.")

# Contagem
ana = votos.count("Ana")
bruno = votos.count("Bruno")
carlos = votos.count("Carlos")

print("\nResultado da votação:")
print(f"Ana: {ana} votos")
print(f"Bruno: {bruno} votos")
print(f"Carlos: {carlos} votos")

# Descobrir vencedor
maior = max(ana, bruno, carlos)

vencedores = []
if ana == maior:
    vencedores.append("Ana")
if bruno == maior:
    vencedores.append("Bruno")
if carlos == maior:
    vencedores.append("Carlos")

if len(vencedores) == 1:
    print(f"Vencedor: {vencedores[0]}")
else:
    print("Houve empate entre:", ", ".join(vencedores))