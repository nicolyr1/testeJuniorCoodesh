# Desafio Técnico QA - Automation Exercise

Este repositório contém a solução para o desafio técnico de automação, cobrindo fluxos de interface Web e testes de API. O projeto foi estruturado seguindo as melhores práticas de **Clean Code** e a arquitetura **Page Object Model (POM)**.

## 🛠️ Tecnologias e Versões
*   **Python:** 3.12+ (Executado e validado na versão 3.14)
*   **Playwright:** Framework principal para automação Web (Resiliente e sem esperas fixas).
*   **Pytest:** Runner para execução e gerenciamento dos testes.
*   **Faker:** Geração de dados dinâmicos para o registro de novos usuários.
*   **Requests:** Biblioteca para validação do endpoint de API.

## 📁 Estrutura do Projeto
```text
desafio_junior/
###
├── pages/                  # Camada Page Objects (Lógica e Seletores)
│   └── automation_pages.py
├── tests/                  # Camada de Testes (Asserções)
│   ├── test_registro.py    # Desafio 01: Registro E2E
│   ├── test_carrinho.py    # Desafio 02: Inventário e Cálculos
│   └── test_api.py         # Desafio API: Lista de produtos
├── conftest.py             # Configuração de Fixtures e Browser
└── README.md               # Documentação
```

## 🚀 Como Executar

### 1. Instalar as dependências
```bash
pip install pytest-playwright faker requests
```

### 2. Instalar os binários
```bash
python -m playwright install chromium
```

### 3. Rodar todos os Testes
```bash
python -m pytest
```

### 4. Rodar com interface visual (Headed)
```bash
python -m pytest --headed
```

## 🎯 Cobertura dos Desafios
Web: Registro E2E
Fluxo completo de criação de conta utilizando dados dinâmicos. Validação da mensagem de sucesso "ACCOUNT CREATED!" e parágrafos de confirmação detalhados.

Web: Manipulação de Inventário
Adição de 4 unidades de um produto ao carrinho. Validação da quantidade no resumo e verificação lógica de valores: (Preço Unitário * 4) == Preço Total.

API: Lista de Produtos
Validação do endpoint GET /api/productsList garantindo Status Code 200 e integridade dos dados retornados (lista não nula e com campos válidos).
