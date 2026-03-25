print("--- Calcule seu consumo de energia! ---")
# Entrada de informações
nome = input("Insira o nome do aparelho: ").strip().title()
try:
    # Informações
    potencia = float(input("Potência do aparelho (W): "))
    uso = float(input("Uso diário (horas estimadas): "))
    if potencia <= 0: print("Erro: A potência deve ser maior que zero.")
    if uso <= 0: print("Erro: As horas de uso devem ser maior que zero.")
    else:
        # Processamento
        consumo_mensal = potencia * uso * 30
        consumo = consumo_mensal / 1000
        valor_mensal = consumo * 0.90
except ValueError:
    print("Por favor, insira apenas números (use ponto para decimais.)")

# Saída de informações
print(f"Aparelho: {nome}")
print(f"Consumo estimado: {consumo}")
print(f"Valor mensal: R$ {valor_mensal} por kWh.")