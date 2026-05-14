from pages.automation_pages import AutomationPages
from faker import Faker

fake = Faker()

def test_registro_e2e(page):
    automation = AutomationPages(page)
    automation.ir_para_login()

    nome = fake.name()
    email = fake.email()
    senha = "SenhaSegura123"

    automation.preencher_cadastro_inicial(nome, email)
    automation.preencher_formulario_completo(senha)

    titulo, paragrafos = automation.obter_mensagem_sucesso_completa()
    assert titulo.upper() == "ACCOUNT CREATED!"
    assert any("successfully created!" in p for p in paragrafos)
