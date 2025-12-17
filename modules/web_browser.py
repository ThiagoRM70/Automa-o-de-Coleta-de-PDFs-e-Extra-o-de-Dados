from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
import time

def iniciar_navegador(url_alvo):
    
    # Abrindo navegador
    try:
        navegador = webdriver.Chrome()

        # Aguardar o carregamento
        wait = WebDriverWait(navegador, 30)
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
    
    except Exception as e:
        print(f"Erro ao abrir o site: {e}")
    
    # Acessar o site
    try:
        navegador.get(url_alvo)
        navegador.maximize_window()
        
        # Espera o site carregar (pode usar esperas explícitas aqui)
        # Aguardar o carregamento
        wait = WebDriverWait(navegador, 30)
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        return navegador
    
    except Exception as e:
        print(f"Erro ao acessar o site: {e}")
        return None
    
def web_login(navegador, cpf, senha):
    
    # Criar uma instância de Actions 
    actions = ActionChains(navegador)
    try:
        # Campo Login
        campo_cpf = navegador.find_element(By.ID, "login")
        campo_cpf.click()
        actions.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
        time.sleep(0.5)
        campo_cpf.send_keys(cpf)
        time.sleep(1)

        # Campo Senha
        campo_senha = navegador.find_element(By.ID, "password")
        campo_senha.click()
        campo_senha.clear()
        campo_senha.send_keys(senha)
        campo_senha.send_keys(Keys.ENTER)

        # Aguardar o carregamento
        wait = WebDriverWait(navegador, 30)
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")


    except Exception as e:
        print(f"Erro no processo de login: {e}")
        

def navegar_web(navegador, identificador: str, tipo_busca="name"):
    try:
        wait = WebDriverWait(navegador, 10)
        
        if tipo_busca.lower() == "id":
            tipo = By.ID
        elif tipo_busca.lower() == "class":
            # Para classes com pontos ou múltiplas classes
            tipo = By.CSS_SELECTOR
            identificador = f".{identificador.replace(' ', '.')}"
        elif tipo_busca.lower() == "xpath":
            tipo = By.XPATH
        else:
            tipo = By.NAME
            
        elemento = wait.until(EC.element_to_be_clickable((tipo, identificador)))
        
        # DICA DE OURO: Se o .click() normal falhar em <span>, use JavaScript
        try:
            elemento.click()
        except:
            navegador.execute_script("arguments[0].click();", elemento)
            
        print(f"Sucesso: Interagiu com '{identificador}'")
        
    except Exception as e:
        print(f"Erro ao tentar clicar em '{identificador}': {e}")