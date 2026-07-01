# Importações
from config import (
    notion,
)

from basedosclientes import adicionar_cliente


adicionar_cliente(
    cliente = "Maria Fonseca",
    preco = 79.99,
    telefone = "11045830322",
    endereco = "Rua Marconliy ferreira",
    visita = True,
    local = "Prédios"
)