

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time




#configurar o webdriver do Chrome
servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

#acessar um site e maximizar a janela do navegador
navegador.get("https://www.hashtagtreinamentos.com")
navegador.maximize_window()

#selecionar um elemento na tela
botao_verde = navegador.find_element("class name", "botao-verde")

#clicar em um elemento
botao_verde.click()

#selecionar as abas do navegador
abas = navegador.window_handles
navegador.switch_to.window(abas[1])

#preencher um campo de texto
navegador.get("https://www.hashtagtreinamentos.com/curso-python")
navegador.find_element("id", "firstname").send_keys("Felipe")
navegador.find_element("id", "email").send_keys("febatata@gmail.com")
navegador.find_element("id", "phone").send_keys("11999999999")
botao_enviar = navegador.find_element("id", "_form_2475_submit")


#colocar o elemento em foco na tela
navegador.execute_script("arguments[0].scrollIntoView({block: 'center'});", navegador.find_element("id", "_form_2475_submit"),
                        botao_enviar)

#clicar no botão de enviar
navegador.find_element("id", "_form_2475_submit").click()


espera = WebDriverWait(navegador, 10)

espera.until(EC.element_to_be_clickable(botao_enviar))




time.sleep(10)