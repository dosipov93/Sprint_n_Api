import pytest
import allure
from utils.generator import get_test_image, generate_data
from utils.data import VALID_AD_DATA, UPDATED_AD_DATA
from helpers import ApiClient
from constants import Key, Error, Success


class TestAds:
    @allure.title('Успешное создание объявления')
    def test_create_ad_success(self, registered_user):
       with get_test_image(1) as img:
           files_data = {
               Key.IMAGES: ('test.jpg', img, 'image/jpeg' )
           }
           response = ApiClient.create_ad(registered_user[Key.TOKEN], VALID_AD_DATA, files_data)
           response_json = response.json()
           assert response.status_code == 201, (
                'Статус-код создания объявления неверный '
                f'Ожидался: 201, получен: {response.status_code}'
           )
           assert response_json.get(Key.AD_ID) is not None, (
                'ID объявления отсутствует в ответе.'
            )
           
    @allure.title('Успешное редактирование  текстового поля "price" объявления')
    def test_update_ad_text(self, created_ad):
        payload = {**VALID_AD_DATA, **UPDATED_AD_DATA}
        response = ApiClient.update_ad(
            created_ad[Key.TOKEN],
            created_ad[Key.AD_ID],
            data=payload
        )
        response_json = response.json()
        assert response.status_code == 200, (
            f'Статус-код редактирования объявления неверный. '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.PRICE) == UPDATED_AD_DATA.get(Key.PRICE), (
            f'Цена не обновилась.'
        )

    @allure.title('Успешное редактирование изображения объявления')
    def test_update_ad_image(self, created_ad, second_image_payload):
        response = ApiClient.update_ad(
            created_ad[Key.TOKEN],
            created_ad[Key.AD_ID],
            data=VALID_AD_DATA,
            files_data=second_image_payload
        )
        assert response.status_code == 200, (
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response.json().get(Key.IMG1) is not None, (
            'Сервер не вернул ссылку на новое изображение.'
        )

    @allure.title('Ошибка при редактировании чужого объявления')
    def test_update_other_user_ad_fail(self, created_ad):
        other_data = generate_data()
        other_response = ApiClient.register(
            other_data[Key.EMAIL],
            other_data[Key.PASSWORD],
            other_data[Key.SUBMIT_PASSWORD]
        )
        other_token = other_response.json().get(Key.ACCESS_TOKEN).get(Key.ACCESS_TOKEN)
        response = ApiClient.update_ad(
            other_token,
            created_ad[Key.AD_ID],
            data=VALID_AD_DATA
        )
        response_json = response.json()
        assert response.status_code == 401, (
            f'Ожидался: 401, получен: {response.status_code}'
        )
        assert response_json.get(Key.MESSAGE) == Error.NO_EDIT_PERMISSION, (
            'Сообщение об ошибке не верное. '
            f'Ожидалось: "{Error.NO_EDIT_PERMISSION}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

    @allure.title('Успешное удаление объявления')
    def test_delete_ad_success(self, created_ad):
        response = ApiClient.delete_ad(
            created_ad[Key.TOKEN],
            created_ad[Key.AD_ID]
        )
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код удаления объявления неверный. '
            f'ожидался 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.MESSAGE) == Success.AD_DELETED, (
            'Неверный текст ответа. '
            f'Ожидалось: "{Success.AD_DELETED}", получено: "{response_json.get(Key.MESSAGE)}"'
        )
