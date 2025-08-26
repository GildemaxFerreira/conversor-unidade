# -*- coding: utf-8 -*-

def celsius_para_fahrenheit(celsius):
    """Converte graus Celsius para Fahrenheit."""
    return (celsius * 9/5) + 32

def fahrenheit_para_celsius(fahrenheit):
    """Converte graus Fahrenheit para Celsius."""
    return (fahrenheit - 32) * 5/9

def km_para_milhas(km):
    """Converte quilômetros para milhas."""
    return km * 0.621371

def milhas_para_km(milhas):
    """Converte milhas para quilômetros."""
    return milhas / 0.621371

def kg_para_libras(kg):
    """Converte quilogramas para libras."""
    return kg * 2.20462

def libras_para_kg(libras):
    """Converte libras para quilogramas."""
    return libras / 2.20462

def mostrar_menu():
    """Exibe o menu de opções para o usuário."""
    print("\n--- Conversor de Unidades ---")
    print("1: Celsius para Fahrenheit")
    print("2: Fahrenheit para Celsius")
    print("3: Quilômetros para Milhas")
    print("4: Milhas para Quilômetros")
    print("5: Quilogramas para Libras")
    print("6: Libras para Quilogramas")
    print("0: Sair")

def main():
    """Função principal que executa o programa."""
    while True:
        mostrar_menu()
        
        try:
            opcao = int(input("Escolha uma opção: "))

            if opcao == 0:
                print("Até logo!")
                break
            
            valor = float(input("Digite o valor a ser convertido: "))

            if opcao == 1:
                resultado = celsius_para_fahrenheit(valor)
                print(f"{valor}°C é igual a {resultado:.2f}°F")
            elif opcao == 2:
                resultado = fahrenheit_para_celsius(valor)
                print(f"{valor}°F é igual a {resultado:.2f}°C")
            elif opcao == 3:
                resultado = km_para_milhas(valor)
                print(f"{valor} km é igual a {resultado:.2f} milhas")
            elif opcao == 4:
                resultado = milhas_para_km(valor)
                print(f"{valor} milhas é igual a {resultado:.2f} km")
            elif opcao == 5:
                resultado = kg_para_libras(valor)
                print(f"{valor} kg é igual a {resultado:.2f} libras")
            elif opcao == 6:
                resultado = libras_para_kg(valor)
                print(f"{valor} libras é igual a {resultado:.2f} kg")
            else:
                print("Opção inválida! Tente novamente.")

        except ValueError:
            print("Erro: Por favor, digite um número válido.")

# Ponto de entrada do programa
if __name__ == "__main__":
    main()