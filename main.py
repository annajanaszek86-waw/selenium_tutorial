from selenium.webdriver import Chrome
from time import sleep

#klasa Chrome jest klasa dziedziczaca po webdriver, moga byc inne wyszukiwarki
#driver = Firefox() i mają te same metody
#tworzenie klasy (Adam=człowiek) może być chroomium

driver = Chrome()
#driver = webdriver.Chrome()
#otwarcie strony
driver.get("https://www.kozminski.edu.pl/pl")
#maksymalizacja
driver.maximize_window()
sleep(5)
driver.quit()