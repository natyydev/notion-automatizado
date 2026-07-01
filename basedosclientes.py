from config import notion, CLIENTES_D8

def adicionar_cliente(
        cliente,
        preco,
        telefone,
        endereco,
        visita,
        local
):
    notion.pages.create(
        parent={
            "database_id" : CLIENTES_D8
        },
         properties={

            "Cliente": {
                "title": [
                    {
                        "text": {
                            "content": cliente
                        }
                    }
                ]
            },

            "Preço": {
                "number": float(preco)
            },

            "Telefone": {
                "rich_text": [
                    {
                        "text": {
                            "content": telefone
                        }
                    }
                ]
            },

            "Endereço": {
                "rich_text": [
                    {
                        "text": {
                            "content": endereco
                        }
                    }
                ]
            },

            "Chamou Visita Técnica": {
                "checkbox": visita
            },

            "Selecionar": {
                "select": {
                    "name": local
                }
            }

        }
    )

def alterar_cliente():
    notion.page.upgrade(
        "CLIENTES_D8"
    )
    