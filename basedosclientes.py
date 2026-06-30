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

            "Clientes": {
                "title": [
                    {
                        "text": {
                            "content": cliente
                        }
                    }
                ]
            },

            "Preço": {
                "number": preco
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