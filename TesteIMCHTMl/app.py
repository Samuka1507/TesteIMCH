# Função principal para calcular e classificar o IMC
def calcular_imc():
    print("=== Calculadora de IMC ===")
    
    # Solicita o peso do usuário em quilogramas
    # Utilizamos o float() para permitir números com casas decimais
    try:
        peso = float(input("Digite o seu peso em kg (ex: 70.5): "))
        
        # Solicita a altura do usuário em metros
        altura = float(input("Digite a sua altura em metros (ex: 1.75): "))
        
        # Fórmula do IMC: peso dividido pela altura ao quadrado
        imc = peso / (altura ** 2)
        
        # Exibe o valor do IMC formatado para ter apenas 2 casas decimais
        print(f"\nSeu IMC é: {imc:.2f}")
        
        # Estrutura condicional para classificar o resultado do IMC
        # Baseado nas faixas de classificação da Organização Mundial da Saúde (OMS)
        if imc < 18.5:
            print("Classificação: Abaixo do peso")
        elif 18.5 <= imc < 24.9:
            print("Classificação: Peso normal")
        elif 25.0 <= imc < 29.9:
            print("Classificação: Sobrepeso")
        elif 30.0 <= imc < 34.9:
            print("Classificação: Obesidade Grau I")
        elif 35.0 <= imc < 39.9:
            print("Classificação: Obesidade Grau II")
        else:
            print("Classificação: Obesidade Grau III (Mórbida)")

    # Captura o erro caso o usuário digite letras ou símbolos ao invés de números
    except ValueError:
        print("\nErro: Por favor, digite apenas números válidos. Use ponto para os decimais (ex: 1.75).")

# Chama a função para executar o programa
calcular_imc()