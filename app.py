# Calculadora de Consumo Elétrico Inteligente
# Valor fixo da tarifa
TARIFA = 0,75
# Lista de aparelhos
aparelhos = 
"Televisão",
"geladeira",
"Chuveiro",
"Lava roupa",
"Secador",
"Recarregador de celular",
"Secadora de Roupas"
]
consumos = []
custos = []
print("=== Calculadora de Consumo Elétrico ===\n")
# Entrada de dados
for aparelho in aparelhos:
    print(f"\n--- {aparelho} ---")
    potencia = float(input("Potência (W): "))
    horas = float(input("Horas por dia: "))
    # Cálculo do consumo
    consumo = (potencia * HORAS * 30) / 1000
    # Cálculo de custo
    custo = cosumo * TARIFAconsumo.append((aparelho, consumo))
    custos.append(aparelho, custo))
    ]# Exibição dos resultados
print("\n\n=== RESULTADO FINAL ===")

total_consumo = 0
total_custo = 0

for i in range(len(aparelhos)):
    aparelho = consumos[i][0]
    consumo = consumos[i][1]
    custo = custos[i][1]

    total_consumo += consumo
    total_custo += custo

    print(f"{aparelho}: {consumo:.2f} kWh/mês | Custo: R$ {custo:.2f}")

# Totais
print("\n--- TOTAL ---")
print(f"Consumo total: {total_consumo:.2f} kWh/mês")
print(f"Custo total estimado: R$ {total_custo:.2f}")
