# Projeto: IMC 
# Autor: Caio Augusto
 
SENHA = input('Digite a senha: ')
if SENHA == 'batata':
    print('Senha correta')


    peso = float(input('Digite seu peso: ')) 
    altura = float(input('Digite sua altura: '))
    imc = peso / (altura * altura) 

    print('Seu IMC é: ', imc)

    print(f"Seu IMC é: {imc:.2f}")

    if imc < 18.5:
        print('Abaixo do peso normal')
    elif imc <= 24.5:
        print('Peso normal')
    elif imc <= 29.9:
        print('sobrepeso')
    elif imc <= 34.9:
        print('obesidade 1')
    elif imc <= 39.9:
        print('obesidade 2')
else:
    print('obesidade 3')


