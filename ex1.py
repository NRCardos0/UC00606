"""
Script para validade uma lista de portas de rede.

- Define constantes para portas padronizadas
- Solicitar uma strong de portas
- Verifica se a entrada não está vazia
- Valida se contém apenas números e vírgulas (zero trust)

"""

PORT_HTTP = "80"
PORT_HTTPS = "443"
PORT_SSH = "22"
SEPARATOR = ","

ports_input = input("Introduza a lista de portas (ex. 80,443,8080,22): ")
if ports_input == "":
    print("Erro: entrada vazia.")
else:
    valid = True
    for char in ports_input:
        if not (char.isdigit() or char == SEPARATOR)
            valid = False
        if valid:
            print("Entrada válida")
        else:
            print("Erro: apenas número e vírgulas são válidos.")