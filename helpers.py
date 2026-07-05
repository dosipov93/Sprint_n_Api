import requests
import allure
from constants import Api, Key


class ApiClient:

    @staticmethod
    @allure.step('Регистрация пользователя')
    def register(email, password, submit_password):
        payload = {
            Key.EMAIL: email,
            Key.PASSWORD: password,
            Key.SUBMIT_PASSWORD: submit_password
        }
        response = requests.post(Api.SIGNUP, json=payload)
        return response
    
    @staticmethod
    @allure.step('Авторизация пользователя')
    def login(email, password):
        payload = {
            Key.EMAIL: email,
            Key.PASSWORD: password
        }
        response = requests.post(Api.SIGNIN, json=payload)
        return response
    
    @staticmethod
    @allure.step('Создание объявления')
    def create_ad(token, data, files):
        headers = {'Authorization': f'{Key.BEARER}{token}'}
        response = requests.post(Api.CREATE_OFFER, headers=headers, data=data, files=files)
        return response

    @staticmethod
    @allure.step('Обновление объявления')
    def update_ad(token,ad_id, data=None, files_data=None):
        headers = {'Authorization': f'{Key.BEARER}{token}'}
        url = f'{Api.UPDATE_OFFER}/{ad_id}'
        response = requests.patch(url, headers=headers, data=data, files=files_data)
        return response

    @staticmethod
    @allure.step('Удаление объявления')
    def delete_ad(token, ad_id):
        headers = {'Authorization': f'{Key.BEARER}{token}'}
        url = f'{Api.DELETE_LISTING}/{ad_id}'
        response = requests.delete(url, headers=headers)
        return response
    
   
