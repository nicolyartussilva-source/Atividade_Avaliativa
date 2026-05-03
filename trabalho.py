import random

def calcular_retorno(tipo, valor):
    if tipo == 1:
        return valor * random.uniform(-0.5, 1.5)
    elif tipo == 2:
        return valor * random.uniform(-0.2, 0.3)
    elif tipo == 3:
        return valor * random.uniform(0.01, 0.05)
    return 0

def mostrar_resultado(valor_final, retorno):
    print(f"\n📈 Retorno do investimento: R$ {retorno:.2f}")
    print(f"\n💰 Resultado Final: R$ {valor_final:.2f}")
    print("-" * 30)

def bemvindo():
    while True:
        try:
            print("💰 BEM-VINDO AO SIMULADOR INVEST-EASY 💰")
            print("Escolha uma opção:")
            print("1. Simular investimento")
            print("2. Sair")

            opcao = int(input("Digite a opção desejada: "))
            if opcao == 1:
                print("\nEscolha um tipo de investimento:")
                print("1. CriptoMoedas (Alto Risco / Alto Retorno)")
                print("2. Ações (Médio Risco / Retorno Moderado)")
                print("3. Fundos Imobiliários (Baixo Risco / Retorno Constante)")

                tipo_investimento = int(input("Digite a opção desejada: "))
                valor_investimento = float(input("Digite o valor do investimento: "))
            
                retorno = calcular_retorno(tipo_investimento, valor_investimento)

                valor_final = valor_investimento + retorno
                
                mostrar_resultado(valor_final, retorno)

        


            elif opcao == 2:
                print("Obrigado por usar o Simulador Invest-Easy! Até a próxima!")
                break

        except ValueError:
            print("Opção inválida. Por favor, tente novamente.")
            break
    


bemvindo()
        
        

    





