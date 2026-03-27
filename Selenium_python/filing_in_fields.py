#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager


def open_browser(driver): #Открытие сайта указанным браузером
    try:
        # Базовый URL тестового сайта SauceDemo
        base_url = 'https://www.saucedemo.com/'
        # Переход на указанную страницу в браузере
        driver.get(base_url)
        # Установка размера окна браузера в разрешение 1920x1080 (FHD)
        driver.set_window_size(1920, 1080)
    except Exception as e:
        print(f"Ошибка при работе с браузером: {e}") # Вывод ошибки в случае её возникновения
    finally:
        close_browser(driver) # Закрытие браузера


def close_browser(driver): #Закрытие сайта указанным браузером
    # Задержка перед выполнением следующей команды
    time.sleep(5)
    #Закрытие сайта
    driver.close()


def fill_in_the_fields(driver):
    # Получение ссылки на элемент (поле) ввода имени пользователя по его ID
    user_name = driver.find_element(By.ID, 'user-name')
    # Установка значения имени пользователя в поле ввода имени пользователя
    user_name.send_keys('standard_user')
    # Задержка перед выполнением следующей команды
    time.sleep(2)
    # получение ссылки на элемент (поле) ввода пароля пользователя по его ID
    user_password = driver.find_element(By.ID, 'password')
    # Установка значения пароля пользователя в поле ввода пароля
    user_password.send_keys('secret_sauce')


def main(): #Основная программа
    # получение web драйвера браузера Chrome
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    open_browser(driver) #Открытие сайта
    fill_in_the_fields(driver) #Заполнение полей
    close_browser(driver) #Закрытие браузера


if __name__ == '__main__':
    main()