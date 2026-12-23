import requests
import pytest
import allure
from data.url import URL
from data.order_data import ORDER_DATA
from data import api_data


class TestCreatingOrder:
    #можно указать один из цветов — BLACK или GREY
    #можно указать оба цвета
    #можно совсем не указывать цвет
    #тело ответа содержит track
    @allure.title('Создание заказа')
    @allure.description('Проверка на то, что: (1)можно указать один из цветов — BLACK или GREY, (2)можно указать оба цвета, (3)можно совсем не указывать цвет, (4)тело ответа содержит track')
    @pytest.mark.parametrize('order_data', ORDER_DATA)
    def test_creating_order(self, order_data):
        endpoint = f"{URL}{api_data.ORDERS_END}"
        response = requests.post(endpoint, json=order_data)
        assert response.status_code == 201
        assert response.json()['track'] is not None
