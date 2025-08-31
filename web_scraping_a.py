from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_alibaba_products(url):
    # Configurar el driver de Selenium 
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get(url)

    # Esperar a que la página cargue y se renderice completamente 
    time.sleep(10)

    # Obtener el HTML de la página después de que se renderice el contenido dinámico
    html = driver.page_source
    driver.quit()

    soup = BeautifulSoup(html, 'html.parser')
    # Buscar los contenedores de los productos 
    # Se debe inspeccionar el código HTML para encontrar los selectores correctos
    product_elements = soup.find_all('div', class_='fy26-product-card-wrapper list-card fy26-product-card searchx-offer-item')
    data = []
    for product in product_elements:
        try:
            # Extraer datos específicos de cada producto 
            name = product.find('h2', class_='searchx-product-e-title').text.strip() 
            price = product.find('div', class_='searchx-product-price-price-main').text.strip() 
            link = product.find('a')['href'] 
            data.append({'Nombre': name, 'Precio': price, 'Enlace': link})
        except:
            # Ignorar si no se encuentran algunos elementos
            continue

    # Convertir a un DataFrame de pandas para fácil manejo
    df = pd.DataFrame(data)
    return df

# URL de búsqueda de Alibaba
url_busqueda = "https://spanish.alibaba.com/trade/search?spm=a2700.product_home_newuser.home_new_user_first_screen_fy23_pc_search_bar.historyItem_pos_1&tab=all&SearchText=Maquinas+para+fabricar+tabique+de+barro&has4Tab=true"

# Ejecutar el scraping
productos_df = scrape_alibaba_products(url_busqueda)

# Guardar los datos en un archivo CSV
productos_df.to_csv('productos_alibaba_maquinas.csv', index=False)
print("Datos extraídos y guardados en 'productos_alibaba_maquinas.csv'")