
#---------------------------CATALOGO DE COMPRAS---------------------------

catalogo_produtos = {
    "leite": 4.50,
    "pão": 5.00,
    "arroz": 10.00,
    "café": 90.00
}

#---------------------------CARRINHO---------------------------

carrinho = {
}

#---------------------------TOTAL---------------------------

total = 0

#---------------------------CICLO INICIAL---------------------------

while True:

#---------------------------MENU INICIAL---------------------------

    print("-------------------------------------------------------")
    #=============INSERIR A AÇÃO QUE DESEJA REALIZAR=============
    menu1 = input("Insira o numero da ação que deseja realizar:\n1-Adicionar produtos ao carrinho\n2-Remover produtos do carrinho\n3-Finalizar compra\n")
    
    #=============ENQUANTO O MENU FOR DIVERENTE DE 1,2 E 3 MANTER O CICLO=============
    while menu1 != "1" and menu1 != "2" and menu1 != "3":
        print("-------------------------------------------------------")
        print("ERRO!\nO valor inserido é invalido ou não é um numero.")
        print("-------------------------------------------------------")
        #=============INSERIR A AÇÃO QUE DESEJA REALIZAR=============
        menu1 = input("Insira o numero da ação que deseja realizar:\n1-Adicionar produtos ao carrinho\n2-Remover produtos do carrinho\n3-Finalizar compra\n")

    match menu1:

#---------------------------ADICIONAR PRODUTOS---------------------------
        
        case "1":

            #=============CICLO DE ADIÇÃO=============
            while True:

                #=============EXIBIR CATALOGO=============
                print("-------------------------------------------------------")
                print("PRODUTOS DIPONIVEIS NA LOJA:")
                for chave, valor in catalogo_produtos.items():
                    print(chave, valor)

                #=============INSERIR PRODUTOS OU FINALIZAR=============
                print("-------------------------------------------------------")
                selecionar_produtos = input("Insira o nome do produto que deseja adicionar no carrinho.\nCaso queira encerrar esta ação digite 'finalizar':\n").lower()

                #=============CASO SEJA DIGITADO 'finalizar' QUEBRAR CICLO=============
                if selecionar_produtos == "finalizar":
                    break

                #=============CASO PRODUTO JA EXITE NO CARRINHO=============
                if selecionar_produtos in carrinho:

                #=============CICLO DE TENTATIVA=============
                    while True:
                        #=============TENTA INSERIR QUANTIDADE=============
                        try:
                            print("-------------------------------------------------------")
                            selecionar_qtdd = int(input("Insira o quantidade desse produto que deseja:\n"))
                            #=============ENQUANTO O VALOR INSERIDO FOR MENOR OU IGUAL A 0 O CICLO CONTINUA=============
                            while selecionar_qtdd >= 0:
                                print("-------------------------------------------------------")
                                print("ERRO!\nO valor adicionado é menor ou igual a 0")
                                print("-------------------------------------------------------")
                                selecionar_qtdd = int(input("Insira o quantidade desse produto que deseja:\n"))
                            break
                        #=============SE TER ERRO NÃO QUEBRA O CODIGO=============
                        except ValueError:
                            print("-------------------------------------------------------")
                            print("ERRO!\nO valor inserido não é um numero")

                    #=============SOMA A QUANTIA ORIGINAL A QUANTIA INSERIDA=============
                    carrinho[selecionar_produtos]["quant"] += selecionar_qtdd
                    print("-------------------------------------------------------")
                    print("O produto inserido já esta no carrinho!\nA quantia inserido foi somada a quantia original.")

                #=============CASO PRODUTO NÃO ESTEJA NO CARRINHO=============
                else:

                    #=============CASO PRODUTO INSERIDO ESTEJA NO CATALOGO=============
                    if selecionar_produtos in catalogo_produtos:

                        #=============CICLO DE TENTATIVA=============
                        while True:
                            #=============TENTA INSERIR QUANTIDADE=============
                            try:
                                print("-------------------------------------------------------")
                                selecionar_qtdd = int(input("Insira o quantidade desse produto que deseja:\n"))
                                #=============ENQUANTO O VALOR INSERIDO FOR MENOR OU IGUAL A 0 O CICLO CONTINUA=============
                                while selecionar_qtdd <= 0:
                                    print("-------------------------------------------------------")
                                    print("ERRO!\nO valor adicionado é menor ou igual a 0")
                                    print("-------------------------------------------------------")
                                    selecionar_qtdd = int(input("Insira o quantidade desse produto que deseja:\n"))
                                break
                            #=============SE TER ERRO NÃO QUEBRA O CODIGO=============
                            except ValueError:
                                print("-------------------------------------------------------")
                                print("ERRO!\nO valor inserido não é um numero")


                        #=============PRODUTO RECEBE SELECIONAR PRODUTOS=============
                        produto = selecionar_produtos

                        #=============QUANTIDADE RECEBE SELECIONAR QUANTIDADE=============
                        qtdd = selecionar_qtdd

                        #=============VALOR RECEBE O VALOR DA CHAVE DO CATALOGO QUE TEM O MESMO NOME INSERIDO EM 'Selecionar_produtos'=============
                        valor = catalogo_produtos[selecionar_produtos]

                        #=============ADICIONAR AS VARIAVEIS ACIMA NO CARRINHO=============
                        carrinho.update({
                            produto: {"quant": qtdd,
                                    "valor": valor}
                        })

                    #=============CASO PRODUTO INSERIDO NÃO ESTEJA NO CATALOGO=============
                    else:
                        print("-------------------------------------------------------")
                        print("ERRO!\nO produto selecionodo não existe no catalogo")

#---------------------------REMOVER PRODUTOS---------------------------

        case "2":

            #=============CICLO DE REMOÇÃO=============
            while True:

                #=============CASO CARRINHO ESTEJA VAZIO QUEBRAR CICLO=============
                if not carrinho:
                    print("-------------------------------------------------------")
                    print("O carrinho esta vazio!\nSelecione a opção 'Adicionar produtos ao carrinho' para preencher o carrinho.")
                    break
                
                #=============CASO O CONTRARIO=============
                else:

                    #=============EXIBIR CARRINHO=============
                    print("-------------------------------------------------------")
                    for chave, valor in carrinho.items():
                        print(chave, valor)

                    #=============SELECIONAR PRODUTOS PARA REMOVER OU FINALIZAR=============
                    print("-------------------------------------------------------")
                    selecionar_produtos = input("Insira o nome do produto que deseja remover.\nCaso queira encerrar esta ação digite 'finalizar':\n").lower()

                    #=============CASO SEJA INSERIDO 'finalizar' QUEBRAR CICLO=============
                    if selecionar_produtos == "finalizar":
                        break

                    #=============SE PRODUTO ESTA NO CARRINHO=============
                    if selecionar_produtos in carrinho:

                        #=============CICLO DE TENTATIVA=============
                        while True:
                            #=============TENTA INSERIR QUANTIDADE=============
                            try:
                                print("-------------------------------------------------------")
                                selecionar_qtdd = int(input("Insira a quantidade desse produto que deseja remover:\n"))

                                #=============ENQUANTO O VALOR INSERIDO FOR MENOR OU IGUAL A 0 O CICLO CONTINUA=============
                                while selecionar_qtdd <= 0:
                                    print("-------------------------------------------------------")
                                    print("ERRO!\nO valor adicionado é menor ou igual a 0")
                                    print("-------------------------------------------------------")
                                    selecionar_qtdd = int(input("Insira a quantidade desse produto que deseja remover:\n"))
                                break
                            #=============SE TER ERRO NÃO QUEBRA O CODIGO=============
                            except ValueError:
                                print("-------------------------------------------------------")
                                print("ERRO!\nO valor inserido não é um numero")
                        
                        #=============CASO QUANTIA INSERIDA SEJA MENOR QUE A QUANTIA ORIGINAL=============
                        if selecionar_qtdd < carrinho[selecionar_produtos]["quant"]:

                            #=============QUANTIA ORIGINAL É SUBTRAIDA POR QUANTIA INSERIDA=============
                            carrinho[selecionar_produtos]["quant"] -= selecionar_qtdd

                        #=============CASO QUANTIA INSERIDA SEJA MAIOR OU IGUAL A QUANTIA ORIGINAL=============
                        elif selecionar_qtdd >= carrinho[selecionar_produtos]["quant"]:

                            #=============DELETAR PRODUTO=============
                            del carrinho[selecionar_produtos]
                    
                    #=============CASO O PRODUTO NÃO ESTEJA NO CARRINHO=============
                    else:
                        print("-------------------------------------------------------")
                        print("ERRO!\nO produto selecionado não esta no carrinho ou não existe.")
            
#---------------------------FINALIZAR COMPRA---------------------------
        
        case "3":

            #=============CASO CARRINHO ESTEJA VAZIO QUEBRAR CICLO=============
            if not carrinho:
                print("-------------------------------------------------------")
                print("O carrinho esta vazio!\nSelecione a opção 'Adicionar produtos ao carrinho' para preencher o carrinho.")

            else:
                print("-------------------------------------------------------")
                #=============EXIBIR CARRINHO=============
                for chave, valor in carrinho.items():
                    print(chave, valor)

                    #=============TOTAL RECEBE VALOR MULTIPLICADO POR QUANTIDADE DO PRODUTO=============
                    total += carrinho[chave]["valor"] * carrinho[chave]["quant"]
                
                print("-------------------------------------------------------")
                #=============EXIBIR TOTAL=============
                print(total)
                
                #=============REINICIAR=============
                carrinho = {}
                total = 0


