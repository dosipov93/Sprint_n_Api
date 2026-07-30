class Api:
    BASE_URL = "https://qa-desk.education-services.ru/api"
    SIGNUP = f'{BASE_URL}/signup'
    SIGNIN = f'{BASE_URL}/signin'
    CREATE_OFFER = f'{BASE_URL}/create-listing'
    UPDATE_OFFER = f'{BASE_URL}/update-offer'
    DELETE_LISTING = f"{BASE_URL}/listings"

class Key:
    USER = 'user'
    ACCESS_TOKEN = 'access_token'
    TOKEN = 'token'
    ID = 'id'
    EMAIL = 'email'
    PASSWORD = 'password'
    SUBMIT_PASSWORD = 'submitPassword'
    NAME = 'name'
    AD_ID = 'id' 
    AD_NAME = 'name' 
    CATEGORY = 'category'
    CONDITION = 'condition'
    CITY = 'city'
    DESCRIPTION = 'description'
    PRICE = 'price'
    IMAGES = 'images'
    IMG1 = 'img1'
    SUCCESS = 'success'
    MESSAGE = 'message'
    AUTHORIZATION = 'Authorization'
    BEARER = 'Bearer '

class Error:
    USER_EXISTS = 'Почта уже используется'
    NO_EDIT_PERMISSION = 'Оффер не найден или у вас нет прав на его редактирование'

class Success:
    AD_DELETED = "Объявление удалено успешно"