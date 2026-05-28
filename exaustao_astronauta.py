# ============================================
# MONITORAMENTO MATEMATICO DO ASTRONAUTA
# ============================================

# --------------------------------------------
# FUNCAO DO 1 GRAU
# f(x) = ax + b
#
# Calculo de calorias
# --------------------------------------------

def calcular_calorias(passos):

    a = 0.05
    b = 10

    calorias = (a * passos) + b

    return calorias


# ============================================
# PROGRAMA PRINCIPAL
# ============================================

print("===== SISTEMA DO ASTRONAUTA =====")

nome = input("Nome do astronauta: ")

passos = int(input("Quantidade de passos: "))


# Calculo
calorias = calcular_calorias(passos)


# ============================================
# RESULTADOS
# ============================================

print("===== RELATORIO =====")

print("Astronauta:", nome)

print("Passos:", passos)

print("Calorias gastas:", round(calorias, 2), "kcal")


# ============================================
# ALERTAS
# ============================================

if calorias >= 1500:

    print("ALERTA DE EMERGENCIA!")
    print("O astronauta pode desmaiar se continuar.")
    print("DESCANSO IMEDIATO NECESSARIO!")

elif calorias >= 750:

    print("O astronauta deve descansar.")
    print("Necessario recuperar nutrientes perdidos.")

else:

    print("Condicao fisica normal.")