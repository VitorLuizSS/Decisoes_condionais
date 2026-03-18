#Aumento de 10% e 5%

salario = float(input("Digite o salário: "))
anos = int(input("Digite quantos anos trabalha na empresa: "))

if anos >= 10:
    aumento = salario * 0.10
else:
    aumento = salario * 0.05

novo_salario = salario + aumento

print("Aumento: R$", aumento)
print("Novo salário: R$", novo_salario)
