salario = float(input("Digite um salario :" ))
dias_de_atraso = int(input("Digite os dias de atraso : " ))
multa = 0

if dias_de_atraso > 5:

    for dia in range(6, dias_de_atraso +1) :
        multa += salario * 0.02

print(f"O valor da multa é {multa:.2f} ")