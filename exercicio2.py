#Calcule o IML de uma pessoa (altura e peso)

peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura * 2)

if imc < 18.5:
    print("Abaixo do peso")
elif imc <= 24.9:
    print("Peso normal")
elif imc <= 29.9: 
    print("Excesso de peso")
elif imc <= 34.4:
    print("Obesidade classe 1")
elif imc <= 39.9:
    print("Obesidade classe 2")
else:
    print("Obesidade classe 3")

print(f"Seu IMC é: {imc:.2f}")
