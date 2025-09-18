# Americanas Tests - Testes Automatizados Selenium

## Descrição do Projeto
Este projeto contém **testes automatizados em Python usando Selenium** para o site [Americanas](https://www.americanas.com.br/).  
O objetivo é validar funcionalidades básicas de navegação e compra, incluindo busca de produtos, adição ao carrinho, verificação de cores e remoção de itens do carrinho.

O script realizará as seguintes ações no site da Americanas:

1. Abrir a página inicial.

2. Fechar pop-ups de anúncio, se houver.

3. Buscar produtos na barra de pesquisa.

4. Selecionar o primeiro produto da lista de resultados.

5. Adicionar produto ao carrinho.

6. Confirmar cor do produto, se aplicável.

7. Retornar à página inicial para buscar outros produtos.

8. Acessar o carrinho e verificar os itens adicionados.

9. Remover todos os produtos do carrinho.

Este projeto foi criado como parte do aprendizado em **automação de testes e qualidade de software**.

Visão Geral dos Casos de Teste
Abaixo está a representação visual dos casos de teste desenvolvidos para automatização no site Americanas, organizada em uma planilha do Google. Ela detalha cada passo, objetivo e resultado esperado dos testes.
<img width="1685" height="387" alt="Screenshot_3" src="https://github.com/user-attachments/assets/ede3c764-ab50-4d12-adf1-8be2f372098b" />

---

## Linguagem e Tecnologias
- **Linguagem:** Python 3.13
- **Bibliotecas utilizadas:**
  - `selenium` (para automação do navegador)
- **Gerenciador de pacotes:** pip
- **Navegadores suportados:** Google Chrome (via ChromeDriver)
- **IDE recomendada:** VS Code
---
## Instalação

## Como Rodar
1. Clone o repositório:
```bash
git clone https://github.com/Evelyn-Sam13/americanas-tests.git
cd americanas-tests
