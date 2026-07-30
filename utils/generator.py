from faker import Faker
from constants import Key
from pathlib import Path
import uuid


fake = Faker()
FIXTURE_DIR = Path(__file__).parent / 'fixtures'

IMG_CREATE = FIXTURE_DIR / 'first_test_img.jpg'
IMG_UPDATE = FIXTURE_DIR / 'second_test_img.jpg'

def generate_data():
    password = fake.password()
    return {
        Key.EMAIL: uuid.uuid4().hex[:6]+'@yandex.ru',
        Key.PASSWORD: password,
        Key.SUBMIT_PASSWORD: password
    }

def get_test_image(index):
    img_path = IMG_CREATE if index == 1 else IMG_UPDATE
    if not img_path.exists():
        raise FileNotFoundError(f'Тестовое изображение не найдено: {img_path}')
    return img_path.open('rb')