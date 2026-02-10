import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import json
driver = webdriver.Chrome()
wait = WebDriverWait(driver,5)
url = 'http://www.scrapethissite.com/pages/ajax-javascript/#2015'
sleep(1)
driver.get(url)
driver.maximize_window()


year = 2015
jsonready = []

films = driver.find_elements(By.CSS_SELECTOR,"tr.film")

for year in range(2015,2011,-1):
        
        print(year)
        button = driver.find_element(By.LINK_TEXT, str(year)).click()
        wait = WebDriverWait(driver,5)
        wait = wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"table")))
        films = driver.find_elements(By.CSS_SELECTOR,"tr.film")
        for film in films:
                title = film.find_element(By.CSS_SELECTOR, 'td.film-title').text
                
                nomin = film.find_element(By.CSS_SELECTOR, 'td.film-nominations').text
                
                award = film.find_element(By.CSS_SELECTOR, 'td.film-awards').text
                
                jsonready.clear()
                jsonready.append(
                        {       
                                "year":year,
                                "title":title,
                                "price":nomin,
                                "stock":award
                        }
                )
                with open(f"film {title}.json","w", encoding="UTF-8") as file:
                    json.dump(jsonready,file,ensure_ascii=False, indent=2)









