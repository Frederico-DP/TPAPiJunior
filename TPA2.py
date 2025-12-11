# Primeiramente vamos importar as bibliotecas seleniumbase e json
from seleniumbase import SB
import json
import os
from datetime import datetime

# Agora vamos definir a instancia do navegador
# headed=True para mostrar a interface grafica do navegador
with SB(browser="chrome", headed=True) as sb:

    # Vamos comecar salvando o usuario e a senha
    usuario = "standard_user"
    senha = "secret_sauce"

    # Agora vamos entrar no site
    sb.open("https://www.saucedemo.com/ ")

    # WAITS DO LOGIN #
    sb.wait_for_element("#user-name")
    sb.wait_for_element("#password")

    # Agora encontraremos os elementos para fazer login
    sb.type("#user-name", usuario)
    sb.type("#password", senha)

    # Espera o botão de login
    sb.wait_for_element_clickable("#login-button")
    sb.click("#login-button")

    # WAITS DOS PRODUTOS#
    sb.wait_for_element("[data-test='inventory-item-name']")
    sb.wait_for_element("[data-test='inventory-item-desc']")
    sb.wait_for_element("[data-test='inventory-item-price']")

    # Agora vamos comecar a extracao dos dados dos produtos
    nomes = sb.find_elements("[data-test='inventory-item-name']")
    texto_nomes = [elem.text for elem in nomes]
    print(texto_nomes)

    descricoes = sb.find_elements("[data-test='inventory-item-desc']")
    texto_descricoes = [elem.text for elem in descricoes]
    print(texto_descricoes)

    precos = sb.find_elements("[data-test='inventory-item-price']")
    texto_precos = [elem.text for elem in precos]
    print(texto_precos)

    # Vamos criar uma lista de dicionarios
    produtos = []
    for i in range(len(texto_nomes)):
        produto = {
            "nome": texto_nomes[i],
            "descricao": texto_descricoes[i],
            "preco": texto_precos[i]
        }
        produtos.append(produto)

    # WAITS PARA ADICIONAR AO CARRINHO #
    sb.wait_for_element(".btn_inventory")
    botoes = sb.find_elements(".btn_inventory")

    for botao in botoes:
        botao.click()

    # WAIT carrinho #
    sb.wait_for_element_clickable("[data-test='shopping-cart-link']")
    carrinho = sb.find_element("[data-test='shopping-cart-link']")
    carrinho.click()

    # WAIT checkout #
    sb.wait_for_element_clickable("[data-test='checkout']")
    checkout = sb.find_element("[data-test='checkout']")
    checkout.click()

    # WAIT formulário #
    sb.wait_for_element("#first-name")
    sb.wait_for_element("#last-name")
    sb.wait_for_element("#postal-code")

    sb.type("#first-name", "Trainee")
    sb.type("#last-name", "PiJunior")
    sb.type("#postal-code", "31270-901")

    # Continue
    sb.wait_for_element_clickable("#continue")
    continuar = sb.find_element("#continue")
    continuar.click()

    # WAIT informações finais #
    sb.wait_for_element("[data-test='payment-info-value']")
    sb.wait_for_element("[data-test='shipping-info-value']")
    sb.wait_for_element("[data-test='total-label']")

    forma_pagamento = sb.find_element("[data-test='payment-info-value']").text
    print("Forma de pagamento: ", forma_pagamento)

    forma_entrega = sb.find_element("[data-test='shipping-info-value']").text
    print("Forma de entrega: ", forma_entrega)

    valor_total = sb.find_element("[data-test='total-label']").text
    print(valor_total)

    # WAIT finish#
    sb.wait_for_element_clickable("#finish")
    finalizar = sb.find_element("#finish")
    finalizar.click()

    # WAIT
    sb.wait_for_element("[data-test='complete-header']")
    sb.wait_for_element("[data-test='complete-text']")

    mensagem1 = sb.find_element("[data-test='complete-header']").text
    mensagem2 = sb.find_element("[data-test='complete-text']").text

    print(mensagem1)
    print(mensagem2)

    # Criação do JSON
    dados_json = {
        "produtos": produtos,
        "mensagem1": mensagem1,
        "mensagem2": mensagem2
    }

    nome_arquivo = "dados_exportados.json"
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados_json, f, ensure_ascii=False, indent=2)

    # Usamos o wait para facilitar o debug do codigo
    sb.wait(10)