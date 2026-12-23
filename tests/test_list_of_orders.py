import requests
import allure
from data.url import URL
from data import api_data

class TestListOfOrders:
    #Проверь, что в тело ответа возвращается список заказов.
    @allure.title('Получение списка заказов')
    @allure.description('Проверка на то, что в тело ответа возвращается список заказов.') 
    def test_get_list_of_orders(self):
        endpoint = f'{URL}{api_data.ORDERS_END}'
        response = requests.get(endpoint)
        assert response.status_code == 200
        assert type(response.json()["orders"]) == list
        