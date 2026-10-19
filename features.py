
def bmi_calculator(imc, name):
    if imc < 18.5:
        classification = "Abaixo do peso"

    elif imc < 25:
        classification = "Peso normal"

    elif imc < 30:
        classification = "Sobrepeso"

    elif imc < 35:
        classification = "Obesidade grau I"

    elif imc < 40:
        classification = "Obesidade grau II"

    else:
        classification = "Obesidade grau III"

    return f"{name}, sua classificação é: {classification}"
