#endpoints
CREATING_COURIER_POST = 'api/v1/courier/'
LOGIN_COURIER_POST = 'api/v1/courier/login'
ORDERS_END = 'api/v1/orders'

#text of responses
CREATING_COURIER_201 = '{"ok":true}'
CREATING_COURIER_400 = "Недостаточно данных для создания учетной записи"
CREATING_COURIER_409 = "Этот логин уже используется"
LOGIN_COURIER_400 = "Недостаточно данных для входа"
LOGIN_COURIER_404 = "Учетная запись не найдена"