import requests
import allure
from data.url import URL
from helpers import generate_random_string
from data import api_data

class TestCreatingCourier:
    #курьера можно создать
    #запрос возвращает правильный код ответа
    #успешный запрос возвращает {"ok":true}
    @allure.title('Создание курьера')
    @allure.description('Проверка на то, что курьера можно создать, запрос возвращает правильный код ответа, успешный запрос возвращает {"ok":true}')
    def test_creating_courier_201(self):
        endpoint = f"{URL}{api_data.CREATING_COURIER_POST}"
        
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {
                "login": login,
                "password": password,
                "firstName": first_name
            }
        response = requests.post(endpoint, payload)
        assert response.status_code == 201
        assert response.text == api_data.CREATING_COURIER_201

        #постусловие: удаление курьера
        #получаем id
        response_login = requests.post(f"{endpoint}/login",json={"login": login, "password": password})
        courier_id = response_login.json()["id"]

        #удаляем курьера
        response_del = requests.delete(f"{endpoint}/{courier_id}")

    #нельзя создать двух одинаковых курьеров
    @allure.title('Создание двух одинаковых курьеров')
    @allure.description('Проверка на то, что нельзя создать двух одинаковых курьеров')
    def test_creating_identical_couriers_error(self, register_new_courier_and_return_login_password):
        new_courier = register_new_courier_and_return_login_password

        login = new_courier[0]
        password = new_courier[1]
        first_name = new_courier[2]

        endpoint = f"{URL}{api_data.CREATING_COURIER_POST}"
        payload = {
                        "login": login,
                        "password": password,
                        "firstName": first_name
                    }

        identical_courier = requests.post(endpoint, payload)
        assert identical_courier.status_code == 409
        assert identical_courier.json()['message'] == api_data.CREATING_COURIER_409

    #чтобы создать курьера, нужно передать в ручку все обязательные поля
    #запрос без логина
    @allure.title('Создание курьера без логина')
    @allure.description('Проверка на то, что нельзя создать курьера без обязательного поля login')
    def test_creating_courier_without_login_error(self):
        endpoint = f"{URL}{api_data.CREATING_COURIER_POST}"
                
        password = generate_random_string(10)
        first_name = generate_random_string(10)
                
        payload = {
                    "password": password,
                    "firstName": first_name
                }
        response = requests.post(endpoint, payload)
        assert response.status_code == 400
        assert response.json()['message'] == api_data.CREATING_COURIER_400

    #запрос без пароля
    @allure.title('Создание курьера без пароля')
    @allure.description('Проверка на то, что нельзя создать курьера без обязательного поля password')
    def test_creating_courier_without_password_error(self):
        endpoint = f"{URL}{api_data.CREATING_COURIER_POST}"
                    
        login = generate_random_string(10)
        first_name = generate_random_string(10)
                    
        payload = {
                    "login": login,
                    "firstName": first_name
                }
        response = requests.post(endpoint, payload)
        assert response.status_code == 400
        assert response.json()['message'] == api_data.CREATING_COURIER_400

    #запрос без имени
    @allure.title('Создание курьера без имени')
    @allure.description('Проверка на то, что можно создать курьера без поля firstName, потому что оно не является обязательным')
    def test_creating_courier_without_firstname_201(self):
        endpoint = f"{URL}{api_data.CREATING_COURIER_POST}"
                        
        login = generate_random_string(10)
        password = generate_random_string(10)
                        
        payload = {
                    "login": login,
                    "password": password
                }
        response = requests.post(endpoint, payload)
        assert response.status_code == 201
        assert response.text == api_data.CREATING_COURIER_201

        #постусловие: удаление курьера
        #получаем id
        response_login = requests.post(f"{endpoint}/login",json=payload)
        courier_id = response_login.json()["id"]
        
        #удаляем курьера
        response_del = requests.delete(f"{endpoint}/{courier_id}")

    #если создать пользователя с логином, который уже есть, возвращается ошибка
    @allure.title('Создание курьера с логином, который уже есть')
    @allure.description('Проверка на то, что если создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_creating_identical_login_error(self, register_new_courier_and_return_login_password):
        new_courier = register_new_courier_and_return_login_password
    
        login = new_courier[0]
        password = generate_random_string(10)
        first_name = generate_random_string(10)
    
        endpoint = f"{URL}{api_data.CREATING_COURIER_POST}"
        payload = {
                        "login": login,
                        "password": password,
                        "firstName": first_name
                    }
    
        identical_courier = requests.post(endpoint, payload)
        assert identical_courier.status_code == 409
        assert identical_courier.json()['message'] == api_data.CREATING_COURIER_409
    