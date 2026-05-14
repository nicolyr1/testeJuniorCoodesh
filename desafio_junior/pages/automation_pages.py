class AutomationPages:
    def __init__(self, page):
        self.page = page

        self.input_signup_name = "input[data-qa='signup-name']"
        self.input_signup_email = "input[data-qa='signup-email']"
        self.btn_signup = "button[data-qa='signup-button']"
        self.txt_account_created = "h2[data-qa='account-created']"

        self.input_quantity = "#quantity"
        self.btn_add_to_cart = "button.cart"
        self.btn_view_cart = "u:has-text('View Cart')"
        self.cart_quantity = "td.cart_quantity button"
        self.cart_total_price = "p.cart_total_price"

    def ir_para_login(self):
        self.page.goto("https://automationexercise.com/login")

    def preencher_cadastro_inicial(self, nome, email):
        self.page.fill(self.input_signup_name, nome)
        self.page.fill(self.input_signup_email, email)
        self.page.click(self.btn_signup)

    def preencher_formulario_completo(self, senha):

        self.page.check("#id_gender1")
        self.page.fill("#password", senha)
        self.page.select_option("#days", "10")
        self.page.select_option("#months", "May")
        self.page.select_option("#years", "1990")

        self.page.fill("#first_name", "Nicoly")
        self.page.fill("#last_name", "QA")
        self.page.fill("#address1", "Rua de Teste, 123")
        self.page.select_option("#country", "United States")
        self.page.fill("#state", "California")
        self.page.fill("#city", "Los Angeles")
        self.page.fill("#zipcode", "90001")
        self.page.fill("#mobile_number", "123456789")

        self.page.click("button[data-qa='create-account']")

    def obter_mensagem_sucesso_completa(self):

        self.page.wait_for_selector(self.txt_account_created)
        titulo = self.page.locator(self.txt_account_created).inner_text()
        corpo_texto = self.page.locator(".col-sm-9 p").all_inner_texts()
        return titulo, corpo_texto

    def adicionar_produto_quantidade_especifica(self, id_produto, qtd):

        self.page.goto(f"https://automationexercise.com/product_details/{id_produto}")
        self.page.fill(self.input_quantity, str(qtd))
        self.page.click(self.btn_add_to_cart)

        self.page.get_by_role("link", name="View Cart").click()

    def obter_dados_do_carrinho(self):

        preco_unitario = self.page.locator("td.cart_price p").inner_text()
        quantidade = self.page.locator(self.cart_quantity).inner_text()
        preco_total = self.page.locator(self.cart_total_price).inner_text()
        return preco_unitario, quantidade, preco_total
