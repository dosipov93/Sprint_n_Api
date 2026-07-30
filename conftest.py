import pytest
from utils.generator import generate_data, get_test_image
from utils.data import VALID_AD_DATA
from helpers import ApiClient
from constants import Key


@pytest.fixture
def registered_user():
    user_data = generate_data()
    response = ApiClient.register(
        user_data[Key.EMAIL],
        user_data[Key.PASSWORD],
        user_data[Key.SUBMIT_PASSWORD]
    )
    response.raise_for_status()
    token = response.json().get(Key.ACCESS_TOKEN).get(Key.ACCESS_TOKEN)

    yield {
        Key.EMAIL: user_data[Key.EMAIL],
        Key.PASSWORD: user_data[Key.PASSWORD],
        Key.SUBMIT_PASSWORD: user_data[Key.SUBMIT_PASSWORD],
        Key.TOKEN: token
    }

@pytest.fixture
def created_ad(registered_user):
    token = registered_user[Key.TOKEN]
    with get_test_image(1) as img:
        files_data = {
            Key.IMAGES: ("test.jpg", img, "image/jpeg")
        }
        response = ApiClient.create_ad(token, VALID_AD_DATA, files_data)
        ad_id = response.json().get(Key.AD_ID)
    
    yield {
        Key.AD_ID: ad_id,
        Key.TOKEN: token
    }
    try:
        ApiClient.delete_ad(token, ad_id)
    except Exception:
        pass

@pytest.fixture
def second_image_payload():
    with get_test_image(2) as img:
        yield {Key.IMAGES: ("update.jpg", img, "image/jpeg")}
    