from selenium import webdriver
from bs4 import BeautifulSoup

driver = webdriver.Chrome()

def get_product_list():
    # Usar url de lo productos
    #url = "https://www.amazon.com.mx/s?k=utiles+escolares&crid=1IXOPVQFD0H8Y&sprefix=utiles+e%2Caps%2C161&ref=nb_sb_ss_ts-doa-p_1_8"
    url = "https://spanish.alibaba.com/trade/search?spm=a2700.product_home_newuser.home_new_user_first_screen_fy23_pc_search_bar.historyItem_pos_0&tab=all&SearchText=Maquinas+para+fabricar+tabique+de+barro&has4Tab=true"
    driver.get(url)

    soup = BeautifulSoup(driver.page_source, "lxml")
    #doble click a la clase, copiar y pegar
    a_class = "a-link-normal s-underline-text s-underline-link-text s-link-style a-text-normal"
    a_tags  = soup.find_all("a", class_=a_class)
    for a in a_tags:
#        if "$" not in a.text:
            title = a.text.replace("\n","")
            link = a.get("href")
            print("titulo:", title)
            print("link: ", link)
            print("\n")
            detail_link = " https://spanish.alibaba.com" + link if "https" not in link else lin
#            detail_link = "https://www.amazon.com.mx" + link if "https" not in link else link
            get_details(detail_link)

def get_details(url):
      driver.get(url)
      soup = BeautifulSoup(driver.page_source,"lxml")

      price_class = "a-offscreen"
      price = float(soup.find("span", class_=price_class).text.replace("$", "").replace(",",""))
      print("price: ", price)

      description_id = "featurebullets_feature_div"
      description = soup.find("div", id=description_id).text
      print("description: ", description)

get_product_list()

driver.close()