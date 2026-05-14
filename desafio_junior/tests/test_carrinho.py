from pages.automation_pages import AutomationPages

def test_manipulacao_inventario(page):
    automation = AutomationPages(page)

    automation.adicionar_produto_quantidade_especifica(2, 4)

    unitario, qtd, total = automation.obter_dados_do_carrinho()

    assert qtd == "4"

    valor_unit = int(unitario.replace("Rs. ", ""))
    valor_total = int(total.replace("Rs. ", ""))
    assert valor_unit * 4 == valor_total
