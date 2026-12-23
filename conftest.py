import requests
import pytest
from data.url import URL
from data import api_data
from helpers import generate_random_string

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
@pytest.fixture
def register_new_courier_and_return_login_password():
    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post(f"{URL}{api_data.CREATING_COURIER_POST}", data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    #return login_pass 

    #передаем данные в тест
    yield login_pass 

    #после завершения теста
    #получаем id курьера
    response_login = requests.post(f"{URL}{api_data.LOGIN_COURIER_POST}",json={"login": login, "password": password})
    courier_id = response_login.json()["id"]

    #удаляем курьера
    response_delete = requests.delete(f"{URL}{api_data.CREATING_COURIER_POST}{courier_id}")
