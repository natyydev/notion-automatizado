# Importações
from config import (
    notion,
)

from basedosclientes import adicionar_cliente


adicionar_cliente(
    cliente = "Jefferson",
    preco = 49,
    telefone = 1198453022,
    endereco = "Rua Marconliy ferreira",
    visita = False,
    local = None
)