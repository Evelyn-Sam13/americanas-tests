import time
from selenium import webdriver      
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 

# Lista de produtos para pesquisar

produtos = ["fogão 2 bocas" , "cama solteiro" , "geladeira" ] 

# Configurações do Chrome
options = webdriver.ChromeOptions()
prefs = {
    "profile.default_content_setting_values.notifications": 2  # 2 = bloquear notificações
}
options.add_experimental_option("prefs", prefs)

# Iniciar navegador com opções
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.maximize_window()

try:
    # 1. Entrar no site da Americanas
    driver.get("https://www.americanas.com.br/")
    time.sleep(3)  # espera o site carregar

    # 2. Fechar o pop-up de Anúncio
    try:
        botao_fechar = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "close-button-1454703513200"))
        )
        botao_fechar.click()
        print("Pop-up fechado com sucesso")
    except:
        print("Nenhum pop-up apareceu")

    # 3. Realizar busca de produtos
    for produto in produtos: 
        # Espera o campo de busca aparecer e interage
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "search-input"))
        )
        search_box.clear()
        search_box.send_keys(produto)
        search_box.send_keys(Keys.RETURN)

        # 4. Selecionar primeiro produto da lista 
        primeiro_produto = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "h3.ProductCard_productName__mwx7Y"))
        )
        primeiro_produto.click()
        time.sleep(2)

        # 5. Adicionar ao carrinho (clicar no botão "Comprar")
        try:
            botao_comprar = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//div[@data-fs-button-wrapper='true']//span[contains(text(), 'Comprar')]")
                )
            )
            botao_comprar.click()
            print(f"Produto '{produto}' clicado em Comprar.")
            time.sleep(2)
        except:
            print(f"Produto '{produto}' não pôde ser comprado.")
            # Voltar para página inicial e continuar
            driver.get("https://www.americanas.com.br/")
            time.sleep(3)
            continue

        # 6. Confirmar a cor do produto, se aparecer o pop-up
        try:
            botao_confirmar_cor = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//div[@data-fs-button-wrapper='true']//span[contains(text(), 'Sim, continuar')]")
                )
            )
            botao_confirmar_cor.click()
            print("Pop-up de cor confirmado.")
            time.sleep(2)
        except:
            print("Nenhum pop-up de cor apareceu.")

        # 7. Retornar para a página inicial antes da próxima busca
        driver.get("https://www.americanas.com.br/")
        time.sleep(3)

    # 8. Acessar carrinho de compras
    driver.get("https://www.americanas.com.br/checkout#/cart")
    time.sleep(5)

    # 9. Remover todos os produtos do carrinho
    try:
        while True:
            # Buscar todos os botões de remover ativos
            botoes_remover = driver.find_elements(By.CSS_SELECTOR, "a.item-link-remove")
            if not botoes_remover:
                break  # Sai do loop se não houver mais produtos

            # Clicar no primeiro botão disponível
            botoes_remover[0].click()
            print("Produto removido do carrinho.")
            time.sleep(2)  # espera 2s entre cada remoção

        print("✅ Todos os produtos foram removidos do carrinho com sucesso.")
    except:
        print("Não foi possível remover os produtos do carrinho.")

finally:
    time.sleep(5)
    driver.quit()
