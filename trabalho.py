import random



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






        elif opcao == 2:
            print("Obrigado por usar o Simulador Invest-Easy! Até a próxima!")
            break
