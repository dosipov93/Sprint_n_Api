import pytest
import allure
from utils.generator import generate_data
from helpers import ApiClient
from constants import Key, Error

class TestAuth:
    @allure.title('Успешная регистрация нового пользователя с уникальным email')
    def test_register_success(self):
        user_data = generate_data()
        response = ApiClient.register(
            user_data[Key.EMAIL],
            user_data[Key.PASSWORD],
            user_data[Key.SUBMIT_PASSWORD]
        )
        response_json = response.json()
        token = response_json.get(Key.ACCESS_TOKEN).get(Key.ACCESS_TOKEN)
        assert response.status_code == 201, (
            'Статус-код регистрации нового пользователя неверный '
            f'Ожидался: 201, получен: {response.status_code}'
        )
        assert Key.USER in response_json, (
            f'В ответе отсутствует ключ {Key.USER} с данными пользователя'
        )
        assert Key.ACCESS_TOKEN in response_json, (
            f'В ответе отсутствует ключ {Key.ACCESS_TOKEN}'
        )
        assert token.strip(), 'Токен пустой или отсутствует'

    @allure.title('Повторная регистрация пользователя с уже существующим email')
    def test_register_duplicate(self, registered_user):
        response = ApiClient.register(
            registered_user[Key.EMAIL],
            registered_user[Key.PASSWORD],
            registered_user[Key.SUBMIT_PASSWORD]
        )
        response_json = response.json()
        assert response.status_code == 400, (
            'Статус-код регистрации существующего пользователя неверный '
            f'Ожидался: 400, получен: {response.status_code}'
        )
        assert response_json.get(Key.MESSAGE) == Error.USER_EXISTS, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.USER_EXISTS}", получено: "{response_json.get(Key.MESSAGE)}"'
        )
    
    @allure.title('Успешная авторизация ранее зарегистрированного пользователя')
    def test_login_success(self, registered_user):
        response = ApiClient.login(
            registered_user[Key.EMAIL],
            registered_user[Key.PASSWORD]
        )
        response_json = response.json()
        token = response_json.get(Key.TOKEN).get(Key.ACCESS_TOKEN)
        assert response.status_code == 201, (
            'Статус-код авторизации неверный '
            f'Ожидался: 201, получен: {response.status_code}'
        )
        assert Key.USER in response_json, (
            f'В ответе отсутствует ключ {Key.USER} с данными пользователя'
        )
        assert Key.TOKEN in response_json, (
            f'В ответе отсутствует ключ {Key.TOKEN}'
        )
        assert token.strip(), 'Токен пустой или отсутствует'


