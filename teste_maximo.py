# --- A Função a ser Testada ---
# Esta é a função "máxima" que o PDF descreve,
# mas corrigida para funcionar (o PDF tinha erros de digitação).
# O objetivo é retornar o maior valor entre a e b.

def maximo(a, b):
    """
    Recebe dois números (a, b) e retorna o maior entre eles.
    """
    if a > b:
        return a
    else:
        return b

# --- Os Casos de Teste (Teste de Caixa Branca) ---
# O PDF pede para criar 3 casos de teste[cite: 667].
# "Cobertura de código"  significa que precisamos testar
# tanto o 'if' (a > b) quanto o 'else' (a <= b).

print("Iniciando Testes de Caixa Branca para a função maximo(a, b):")
print("-" * 60)

# Caso 1: "verificar se a função retorna corretamente o maior
# número quando o primeiro número é menor que o segundo" (a < b) 
# Valores utilizados[cite: 672]: a=10, b=20
# Este teste deve cobrir o 'else' da nossa função.
valor_a1 = 10
valor_b1 = 20
resultado1 = maximo(valor_a1, valor_b1)
print(f"Teste 1 (a < b): maximo({valor_a1}, {valor_b1})")
print(f"Resultado Esperado: 20")
print(f"Resultado Obtido:   {resultado1}")
print(f"Status: {'SUCESSO' if resultado1 == 20 else 'FALHA'}")
print("-" * 60)

# Caso 2: "verificar se a função retorna corretamente o maior
# número quando o segundo número é menor que o primeiro" (b < a) 
# Valores utilizados[cite: 672]: a=30, b=5
# Este teste deve cobrir o 'if' da nossa função.
valor_a2 = 30
valor_b2 = 5
resultado2 = maximo(valor_a2, valor_b2)
print(f"Teste 2 (a > b): maximo({valor_a2}, {valor_b2})")
print(f"Resultado Esperado: 30")
print(f"Resultado Obtido:   {resultado2}")
print(f"Status: {'SUCESSO' if resultado2 == 30 else 'FALHA'}")
print("-" * 60)

# Caso 3: "verificar se a função retorna corretamente um dos
# números quando ambos são iguais" (a == b) 
# Valores utilizados[cite: 672]: a=7, b=7
# Este é um "teste de valor limite"  e cobre o 'else'.
valor_a3 = 7
valor_b3 = 7
resultado3 = maximo(valor_a3, valor_b3)
print(f"Teste 3 (a == b): maximo({valor_a3}, {valor_b3})")
print(f"Resultado Esperado: 7")
print(f"Resultado Obtido:   {resultado3}")
print(f"Status: {'SUCESSO' if resultado3 == 7 else 'FALHA'}")
print("-" * 60)
print("Testes finalizados.")