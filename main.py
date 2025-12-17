from modules.web_browser import iniciar_navegador, web_login, navegar_web

def main():    
    # 1. Direciona para o site
    url = "https://siriema.imasul.ms.gov.br/"
    cpf = "059.350.191-83"
    senha = "Thaisr1910."
    driver = iniciar_navegador(url)
    
    if driver:
        print("Navegador pronto para a próxima camada!")
        
        # Iniciando o Login
        web_login(driver, cpf=cpf, senha=senha)
        print("Login concluído. Iniciando navegação nas camadas...")

        # Navegando no Site
        navegar_web(driver, '/html/body/div[6]/div[2]/div[1]/div[1]/form/div/ul/li[6]/span/span[1]', tipo_busca="xpath") # Recursos Hídricos
        navegar_web(driver, '/html/body/div[6]/div[2]/div[1]/div[1]/form/div/ul/li[6]/ul/li[1]/span/span[3]', tipo_busca="xpath") # Análise de Outorga
        navegar_web(driver, '/html/body/div[6]/div[2]/div[2]/form/div[1]/div[1]/span[1]/button/span[2]', tipo_busca="xpath") # Botão - Pesquisa
        navegar_web(driver, '/html/body/div[10]/ul/li[6]/a/span[2]', tipo_busca="xpath") # Ícone - Pesquisa
        navegar_web(driver, '/html/body/div[6]/div[2]/div[2]/form/div[7]/div/div/div/fieldset/div/table/tbody/tr[8]/td[2]/input', tipo_busca="xpath") # Caixa de Texto - DURH

        input("Pressione Enter no terminal para fechar o navegador...")

if __name__ == "__main__":
    main()