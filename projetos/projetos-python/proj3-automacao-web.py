from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

navegador.get("https://dlp.hashtagtreinamentos.com/python/minicurso/minicurso-automacao/inscricao")
time.sleep(3)
navegador.find_element('xpath','//*[@id="firstname"]').send_keys("Felipe")
navegador.find_element('xpath','//*[@id="email"]').send_keys("febatata01@gmail.com")
navegador.find_element('xpath','//*[@id="phone"]').send_keys("15999999999")
navegador.find_element('xpath','//*[@id="_form_1925_submit"]').click()

time.sleep(10)