from config import notion, CLIENTES_D8

#Adicionar clientes para o database
def adicionar_cliente(
        cliente,
        preco,
        telefone,
        endereco,
        visita,
        local
):
    notion.pages.create( #Criar uma nova pagina no database
        parent={
            "database_id" : CLIENTES_D8
        },
         properties={ #propiedades para serem adicionadas

            "Cliente": { #nome do cliente
                "title": [
                    {
                        "text": {
                            "content": cliente
                        }
                    }
                ]
            },

            "Preço": { #preço do plano
                "number": float(preco)
            },

            "Telefone": { #telefone
                "rich_text": [
                    {
                        "text": {
                            "content": telefone
                        }
                    }
                ]
            },

            "Endereço": { #endereço
                "rich_text": [
                    {
                        "text": {
                            "content": endereco
                        }
                    }
                ]
            },

            "Chamou Visita Técnica": { #se chamou uma visita técnica
                "checkbox": visita
            },

            "Selecionar": { #Região do cliente
                "select": {
                    "name": local
                }
            }

        }
    )

#Filtro para pesquisar clientes
def filtro(nome_cliente: str): #criando o filtro
    resposta = notion.databases.query( 
        database_id = CLIENTES_D8, #conectando o Database com o filtro
        filter = {
            "property": "Cliente", #pesquisando o cliente pelo nome
            "title": {
                "equals": nome_cliente
            }
        }
    )

    resultados = resposta.get("results", []) #pegando o resultado da função
    if resultados: #se encontrar o cliente vai retornar (futura ultilidade de atualizar cliente e adicionar histórico)
        return resultados[0]
    else: #se não vai dizer que não encontrou
        return None