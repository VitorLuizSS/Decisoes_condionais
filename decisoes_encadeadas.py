#Decisão condicional encadeada

nota = float(input("Digite a nota: "))

if nota >= 9:
    print("Excelente")
elif nota >= 7:
    print("Bom")
elif nota >= 6:
    print("Recuperação")
else:
    print("Reprovado")
