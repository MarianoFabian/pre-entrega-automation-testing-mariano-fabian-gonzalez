# Instrucciones para entrar a la página
from selenium import webdriver
from selenium.webdriver.common.by import By

# Ejecutar para entrar a la página
def login(driver):
    driver.get("https://www.saucedemo.com/")
    
    # Ingresar el usuario
    usuario = driver.find_element(By.ID, "user-name")
    usuario.send_keys("standard_user")
                      
    # Ingresar la contraseña
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    # Click en el boton
    boton = driver.find_element(By.ID, "login-button").click()
