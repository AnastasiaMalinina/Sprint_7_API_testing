import requests
import allure
from data.url import URL
from data import api_data

class TestLoginCourier:
    #курьер может авторизоваться
    #успешный запрос возвращает id
    @allure.title('Авторизация курьера')
    @allure.description('Проверка на то, что курьер может авторизоваться и успешный запрос возвращает id')
    def test_login_courier_200(self, register_new_courier_and_return_login_password):
        endpoint = f"{URL}{api_data.LOGIN_COURIER_POST}"
        new_courier = register_new_courier_and_return_login_password
        
        login = new_courier[0]
        password = new_courier[1]

        payload = {
                    "login": login,
                    "password": password,   
                }

        response = requests.post(endpoint, payload)
        assert response.status_code == 200
        assert response.json()['id'] is not None

    #для авторизации нужно передать все обязательные поля
    #если какого-то поля нет, запрос возвращает ошибку
    #авторизация без логина
    @allure.title('Авторизация без логина')
    @allure.description('Проверка на то, что если логина нет, запрос возвращает ошибку')
    def test_login_without_login_error(self, register_new_courier_and_return_login_password):
        endpoint = f"{URL}{api_data.LOGIN_COURIER_POST}"
        new_courier = register_new_courier_and_return_login_password
                
        password = new_courier[1]
        
        payload = {
                    "password": password,   
                }
        
        response = requests.post(endpoint, payload)
        assert response.status_code == 400
        assert response.json()['message'] == api_data.LOGIN_COURIER_400

    #авторизация без пароля
    @allure.title('Авторизация без пароля')
    @allure.description('Проверка на то, что если пароля нет, запрос возвращает ошибку')
    def test_login_without_password_error(self, register_new_courier_and_return_login_password):
        endpoint = f"{URL}{api_data.LOGIN_COURIER_POST}"
        new_courier = register_new_courier_and_return_login_password
                    
        login = new_courier[0]
            
        payload = {
                    "login": login,   
                }
            
        response = requests.post(endpoint, payload)
        assert response.status_code == 400
        assert response.json()['message'] == api_data.LOGIN_COURIER_400

    #система вернёт ошибку, если неправильно указать логин или пароль
    #если авторизоваться под несуществующим пользователем, запрос возвращает ошибку
    #неправильно указан логин
    @allure.title('Авторизация с неправильным логином')
    @allure.description('Проверка на то, что если логин неверный, запрос возвращает ошибку')
    def test_wrong_login_error(self, register_new_courier_and_return_login_password):
        endpoint = f"{URL}{api_data.LOGIN_COURIER_POST}"
        new_courier = register_new_courier_and_return_login_password

        login = '1111'
        password = new_courier[1]

        payload = {
                    "login": login,
                    "password": password,   
                }
        
        response = requests.post(endpoint, payload)
        assert response.status_code == 404
        assert response.json()['message'] == api_data.LOGIN_COURIER_404

    #неправильно указан пароль
    @allure.title('Авторизация с неправильным паролем')
    @allure.description('Проверка на то, что если пароль неверный, запрос возвращает ошибку')
    def test_wrong_password_error(self, register_new_courier_and_return_login_password):
        endpoint = f"{URL}{api_data.LOGIN_COURIER_POST}"
        new_courier = register_new_courier_and_return_login_password
    
        login = new_courier[0]
        password = '1111'
    
        payload = {
                    "login": login,
                    "password": password,   
                }
            
        response = requests.post(endpoint, payload)
        assert response.status_code == 404
        assert response.json()['message'] == api_data.LOGIN_COURIER_404
